from __future__ import annotations

import csv
import json
import logging
import re
from dataclasses import dataclass
from datetime import UTC, datetime
from io import BytesIO
from pathlib import Path

import sqlalchemy as sa

from app import db
from app.models import (
    MapIcdCodBucket,
    MasCodBucketNode,
    MasCodBucketScheme,
    MasIcd1020192,
)
from app.services.icd_coding_policy import (
    coding_context_for_submission,
    coding_policy_clause,
    policy_excluded_matches,
)
from app.services.icd_coding_value import extract_icd_code
from app.services.icd_search_vocabulary_service import (
    CLASSIFICATION_ICD10,
    FUZZY_MIN_QUERY_LEN,
    RESULT_TIER_EXPANDED,
    RESULT_TIER_FOCUSED,
    fuzzy_vocabulary_matches,
    merge_vocabulary_results,
    rank_focused_by_frequency,
    result_tier,
    spelling_like_clauses,
    spelling_variants,
    vocabulary_matches,
)

DEFAULT_ICD10_2019_2_CSV_PATH = Path(
    "docs/icd-causegrp-mappings/generated/icd10_2019_hierarchy.csv"
)
DEFAULT_ICD10_ALLOWABILITY_OVERRIDES_PATH = Path(
    "docs/icd-causegrp-mappings/migration-artifacts/who-2022-va-icd-cod-2026-revision/"
    "WHO_2022_VA_2026_icd10_allowability_overrides.csv"
)
SOURCE_VERSION = "ICD-10-2019"
SEX_SELECTABLE_OPTIONS = ("both", "female", "male")
AGE_GROUP_SELECTABLE_OPTIONS = ("all", "neonate", "infant", "neonate_infant", "child", "adult")
_OVERRIDE_FIELDS = ("is_coding_selectable", "sex_selectable", "age_group_selectable")
POLICY_EDITABLE_LEVELS = frozenset({"three_character", "detailed_code"})

_THREE_CHARACTER_STUZ_EXCEPTION_RE = re.compile(r"^[STUZ]\d{2}$")
_CODING_ICD_MIN_QUERY_LEN = 2
_CODING_ICD_MAX_RESULTS = 30

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class Icd1020192ImportResult:
    inserted: int
    updated: int
    deactivated: int
    total_rows: int


@dataclass(frozen=True)
class Icd1020192PolicyUpdate:
    is_coding_selectable: bool | None
    sex_selectable: str | None
    age_group_selectable: str | None
    restriction_note: str | None


@dataclass(frozen=True)
class Icd1020192PolicyImportResult:
    total_items: int
    updated_items: int
    reset_items: int
    skipped_items: list[dict[str, str]]


def _parse_bool(value: str) -> bool | None:
    normalized = (value or "").strip().lower()
    if not normalized:
        return None
    if normalized == "true":
        return True
    if normalized == "false":
        return False
    raise ValueError(f"Invalid boolean value: {value!r}")


def _optional_text(value: str) -> str | None:
    cleaned = (value or "").strip()
    return cleaned or None


def _is_default_selectable_three_character(code: str, semantic_level: str) -> bool:
    if semantic_level != "three_character":
        return False
    normalized_code = (code or "").strip().upper()
    return not _THREE_CHARACTER_STUZ_EXCEPTION_RE.match(normalized_code)


def _serialize_row(row: MasIcd1020192, *, child_count: int | None = None) -> dict:
    return {
        "code": row.code,
        "title": row.title,
        "node_type": row.node_type,
        "semantic_level": row.semantic_level,
        "sort_order": row.sort_order,
        "parent_code": row.parent_code,
        "chapter_code": row.chapter_code,
        "chapter_title": row.chapter_title,
        "block_code": row.block_code,
        "block_title": row.block_title,
        "three_character_code": row.three_character_code,
        "three_character_title": row.three_character_title,
        "has_children": row.has_children,
        "child_count": child_count,
        "is_leaf": row.is_leaf,
        "is_three_character_code": row.is_three_character_code,
        "is_detailed_code": row.is_detailed_code,
        "is_coding_selectable": row.is_coding_selectable,
        "sex_selectable": row.sex_selectable,
        "age_group_selectable": row.age_group_selectable,
        "restriction_note": row.restriction_note,
        "is_policy_editable": row.semantic_level in POLICY_EDITABLE_LEVELS,
        "is_active": row.is_active,
    }


def _normalize_query(raw_query: str) -> str:
    return " ".join((raw_query or "").strip().lower().split())


def validate_icd10_2019_2_coding_value_for_submission(
    va_sid: str,
    value: str | None,
) -> None:
    code = extract_icd_code(value, "icd10")
    if code is None:
        raise ValueError("Select a valid ICD-10 code.")

    context = coding_context_for_submission(va_sid)
    if context is None:
        raise LookupError(f"Submission not found: {va_sid}")

    is_allowed = db.session.scalar(
        sa.select(sa.literal(True)).where(
            sa.exists(
                sa.select(MasIcd1020192.code).where(
                    MasIcd1020192.code == code,
                    MasIcd1020192.is_active.is_(True),
                    MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
                    coding_policy_clause(
                        MasIcd1020192,
                        age_group=context["age_group"],
                        sex=context["sex"],
                    ),
                )
            )
        )
    )
    if not is_allowed:
        raise ValueError(f"{code} is not selectable for this submission.")


def _apply_code_filters(query, model, *, coding_filter: str, sex_filter: str, age_filter: str):
    if coding_filter == "active":
        query = query.where(model.is_coding_selectable.is_(True))
    elif coding_filter == "disabled":
        query = query.where(
            sa.or_(model.is_coding_selectable.is_(False), model.is_coding_selectable.is_(None))
        )
    if sex_filter != "any":
        query = query.where(model.sex_selectable == sex_filter)
    if age_filter != "any":
        query = query.where(model.age_group_selectable == age_filter)
    return query


def _code_filter_clause(
    model,
    *,
    coding_filter: str,
    sex_filter: str,
    age_filter: str,
):
    clause = sa.true()
    if coding_filter == "active":
        clause = sa.and_(clause, model.is_coding_selectable.is_(True))
    elif coding_filter == "disabled":
        clause = sa.and_(
            clause,
            sa.or_(model.is_coding_selectable.is_(False), model.is_coding_selectable.is_(None)),
        )
    if sex_filter != "any":
        clause = sa.and_(clause, model.sex_selectable == sex_filter)
    if age_filter != "any":
        clause = sa.and_(clause, model.age_group_selectable == age_filter)
    return clause


def _status_indicator_for_row(
    row: MasIcd1020192,
    *,
    direct_three_character_total: int | None = None,
    direct_three_character_selectable: int | None = None,
    direct_three_character_navigable: int | None = None,
    selectable_detailed_child_count: int | None = None,
) -> str | None:
    if row.semantic_level == "three_character":
        if row.is_coding_selectable:
            return "green"
        if int(selectable_detailed_child_count or 0) > 0:
            return "yellow"
        return "red"
    if row.semantic_level == "detailed_code":
        return "green" if row.is_coding_selectable else "red"
    if row.semantic_level == "block":
        total = int(direct_three_character_total or 0)
        selectable = int(direct_three_character_selectable or 0)
        navigable = int(direct_three_character_navigable or 0)
        if total <= 0 or navigable <= 0:
            return "red"
        if selectable >= total:
            return "green"
        return "yellow"
    return None


def _row_matches_policy_filters(
    row: MasIcd1020192,
    *,
    coding_filter: str,
    sex_filter: str,
    age_filter: str,
) -> bool:
    if coding_filter == "active" and not row.is_coding_selectable:
        return False
    if coding_filter == "disabled" and row.is_coding_selectable:
        return False
    if sex_filter != "any" and row.sex_selectable != sex_filter:
        return False
    if age_filter != "any" and row.age_group_selectable != age_filter:
        return False
    return True


def _block_descendant_stats(
    block_codes: set[str],
    *,
    coding_filter: str,
    sex_filter: str,
    age_filter: str,
) -> dict[str, dict[str, int]]:
    if not block_codes:
        return {}

    rows = list(
        db.session.scalars(
            sa.select(MasIcd1020192).where(MasIcd1020192.is_active.is_(True))
        )
    )
    children_by_parent: dict[str | None, list[MasIcd1020192]] = {}
    selectable_detailed_by_parent: dict[str | None, int] = {}
    filtered_detailed_by_parent: dict[str | None, int] = {}

    for row in rows:
        children_by_parent.setdefault(row.parent_code, []).append(row)
        if row.semantic_level != "detailed_code":
            continue
        if row.is_coding_selectable:
            selectable_detailed_by_parent[row.parent_code] = (
                selectable_detailed_by_parent.get(row.parent_code, 0) + 1
            )
        if _row_matches_policy_filters(
            row,
            coding_filter=coding_filter,
            sex_filter=sex_filter,
            age_filter=age_filter,
        ):
            filtered_detailed_by_parent[row.parent_code] = (
                filtered_detailed_by_parent.get(row.parent_code, 0) + 1
            )

    stats = {
        code: {"total": 0, "selectable": 0, "navigable": 0, "filtered": 0}
        for code in block_codes
    }

    def walk(block_code: str, current_code: str) -> None:
        for child in children_by_parent.get(current_code, []):
            if child.semantic_level == "block":
                walk(block_code, child.code)
            elif child.semantic_level == "three_character":
                stats[block_code]["total"] += 1
                if child.is_coding_selectable:
                    stats[block_code]["selectable"] += 1
                if child.is_coding_selectable or selectable_detailed_by_parent.get(child.code, 0):
                    stats[block_code]["navigable"] += 1
                if coding_filter == "disabled":
                    if _row_matches_policy_filters(
                        child,
                        coding_filter=coding_filter,
                        sex_filter=sex_filter,
                        age_filter=age_filter,
                    ):
                        stats[block_code]["filtered"] += 1
                elif (
                    _row_matches_policy_filters(
                        child,
                        coding_filter=coding_filter,
                        sex_filter=sex_filter,
                        age_filter=age_filter,
                    )
                    or filtered_detailed_by_parent.get(child.code, 0)
                ):
                    stats[block_code]["filtered"] += 1

    for block_code in block_codes:
        walk(block_code, block_code)
    return stats


def _validate_policy_update(
    *,
    is_coding_selectable,
    sex_selectable,
    age_group_selectable,
    restriction_note,
) -> Icd1020192PolicyUpdate:
    if is_coding_selectable not in (True, False, None):
        raise ValueError("is_coding_selectable must be true, false, or null.")
    if sex_selectable not in (*SEX_SELECTABLE_OPTIONS, None):
        raise ValueError("sex_selectable must be one of both, female, male, or null.")
    if age_group_selectable not in (*AGE_GROUP_SELECTABLE_OPTIONS, None):
        raise ValueError(
            "age_group_selectable must be one of all, neonate, infant, neonate_infant, child, adult, or null."
        )
    if restriction_note is not None and not isinstance(restriction_note, str):
        raise ValueError("restriction_note must be a string or null.")
    return Icd1020192PolicyUpdate(
        is_coding_selectable=is_coding_selectable,
        sex_selectable=sex_selectable,
        age_group_selectable=age_group_selectable,
        restriction_note=_optional_text(restriction_note or ""),
    )


def _load_csv_rows(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.exists():
        raise ValueError(f"ICD CSV not found: {csv_path}")

    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        raise ValueError(f"ICD CSV is empty: {csv_path}")

    seen_codes: set[str] = set()
    for row in rows:
        code = (row.get("code") or "").strip()
        if not code:
            raise ValueError("ICD CSV contains a row with empty code")
        if code in seen_codes:
            raise ValueError(f"ICD CSV contains duplicate code: {code}")
        seen_codes.add(code)

    return rows


def import_icd10_2019_2_from_csv(
    csv_path: str | Path = DEFAULT_ICD10_2019_2_CSV_PATH,
    *,
    apply_policy_columns: bool = False,
) -> Icd1020192ImportResult:
    csv_path = Path(csv_path)
    rows = _load_csv_rows(csv_path)
    existing_rows = {
        row.code: row
        for row in db.session.scalars(
            sa.select(MasIcd1020192)
        ).all()
    }

    inserted = 0
    updated = 0
    seen_codes: set[str] = set()

    for sort_order, row in enumerate(rows, start=1):
        code = row["code"].strip()
        seen_codes.add(code)
        record = existing_rows.get(code)
        is_new = record is None
        if is_new:
            record = MasIcd1020192(code=code)
            db.session.add(record)
            inserted += 1
        else:
            updated += 1

        record.title = row["title"].strip()
        record.node_type = row["node_type"].strip()
        record.semantic_level = row["semantic_level"].strip()
        record.sort_order = sort_order
        record.parent_code = _optional_text(row.get("parent_code", ""))
        record.chapter_code = _optional_text(row.get("chapter_code", ""))
        record.chapter_title = _optional_text(row.get("chapter_title", ""))
        record.block_code = _optional_text(row.get("block_code", ""))
        record.block_title = _optional_text(row.get("block_title", ""))
        record.three_character_code = _optional_text(row.get("three_character_code", ""))
        record.three_character_title = _optional_text(row.get("three_character_title", ""))
        record.has_children = bool(_parse_bool(row.get("has_children", "")))
        record.is_leaf = bool(_parse_bool(row.get("is_leaf", "")))
        record.is_three_character_code = bool(
            _parse_bool(row.get("is_three_character_code", ""))
        )
        record.is_detailed_code = bool(_parse_bool(row.get("is_detailed_code", "")))
        record.source_version = SOURCE_VERSION
        record.source_path = str(csv_path)
        record.is_active = True

        if is_new or apply_policy_columns:
            record.is_coding_selectable = _parse_bool(row.get("is_coding_selectable", ""))
            record.sex_selectable = _optional_text(row.get("sex_selectable", ""))
            record.age_group_selectable = _optional_text(row.get("age_group_selectable", ""))
            record.policy_status = row.get("policy_status", "").strip() or "unreviewed"
            record.restriction_note = _optional_text(row.get("restriction_note", ""))

        if (
            is_new
            and _is_default_selectable_three_character(
                code=record.code,
                semantic_level=record.semantic_level,
            )
        ):
            if record.is_coding_selectable is None:
                record.is_coding_selectable = True
            if record.sex_selectable is None:
                record.sex_selectable = "both"
            if record.age_group_selectable is None:
                record.age_group_selectable = "all"

    deactivated = 0
    for code, record in existing_rows.items():
        if code in seen_codes or not record.is_active:
            continue
        record.is_active = False
        deactivated += 1

    db.session.commit()
    return Icd1020192ImportResult(
        inserted=inserted,
        updated=updated,
        deactivated=deactivated,
        total_rows=len(rows),
    )


def get_icd10_2019_2_stats() -> dict[str, int]:
    rows = db.session.execute(
        sa.select(
            sa.func.count().label("total_rows"),
            sa.func.count().filter(MasIcd1020192.is_active.is_(True)).label("active_rows"),
            sa.func.count().filter(MasIcd1020192.semantic_level == "chapter").label("chapters"),
            sa.func.count().filter(MasIcd1020192.semantic_level == "block").label("blocks"),
            sa.func.count()
            .filter(MasIcd1020192.semantic_level == "three_character")
            .label("three_character_rows"),
            sa.func.count()
            .filter(MasIcd1020192.semantic_level == "detailed_code")
            .label("detailed_rows"),
        )
    ).mappings().one()
    return {key: int(value or 0) for key, value in rows.items()}


def list_icd10_2019_2_children(
    parent_code: str | None = None,
    *,
    coding_filter: str = "any",
    sex_filter: str = "any",
    age_filter: str = "any",
) -> list[dict]:
    child_count_sq = (
        sa.select(
            MasIcd1020192.parent_code.label("parent_code"),
            sa.func.count().label("child_count"),
        )
        .where(MasIcd1020192.is_active.is_(True))
        .group_by(MasIcd1020192.parent_code)
        .subquery()
    )
    selectable_detailed_child_count_sq = (
        sa.select(
            MasIcd1020192.parent_code.label("three_character_code"),
            sa.func.count().label("selectable_detailed_child_count"),
        )
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level == "detailed_code",
            MasIcd1020192.is_coding_selectable.is_(True),
        )
        .group_by(MasIcd1020192.parent_code)
        .subquery()
    )
    block_status_sq = (
        sa.select(
            MasIcd1020192.parent_code.label("block_code"),
            sa.func.count().label("direct_three_character_total"),
            sa.func.count()
            .filter(MasIcd1020192.is_coding_selectable.is_(True))
            .label("direct_three_character_selectable"),
            sa.func.count()
            .filter(
                sa.or_(
                    MasIcd1020192.is_coding_selectable.is_(True),
                    selectable_detailed_child_count_sq.c.selectable_detailed_child_count
                    > 0,
                )
            )
            .label("direct_three_character_navigable"),
        )
        .outerjoin(
            selectable_detailed_child_count_sq,
            selectable_detailed_child_count_sq.c.three_character_code
            == MasIcd1020192.code,
        )
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level == "three_character",
        )
        .group_by(MasIcd1020192.parent_code)
        .subquery()
    )
    filtered_detailed_sq = _apply_code_filters(
        sa.select(
            MasIcd1020192.code,
            MasIcd1020192.parent_code,
        ).where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level == "detailed_code",
        ),
        MasIcd1020192,
        coding_filter=coding_filter,
        sex_filter=sex_filter,
        age_filter=age_filter,
    ).subquery()
    three_character_filtered_child_count_sq = (
        sa.select(
            filtered_detailed_sq.c.parent_code.label("three_character_code"),
            sa.func.count().label("filtered_child_count"),
        )
        .group_by(filtered_detailed_sq.c.parent_code)
        .subquery()
    )
    filtered_three_character_query = (
        sa.select(
            MasIcd1020192.code,
            MasIcd1020192.parent_code,
        )
        .outerjoin(
            three_character_filtered_child_count_sq,
            three_character_filtered_child_count_sq.c.three_character_code
            == MasIcd1020192.code,
        )
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level == "three_character",
        )
    )
    filtered_three_character_clause = _code_filter_clause(
        MasIcd1020192,
        coding_filter=coding_filter,
        sex_filter=sex_filter,
        age_filter=age_filter,
    )
    if coding_filter == "disabled":
        filtered_three_character_query = filtered_three_character_query.where(
            filtered_three_character_clause
        )
    else:
        filtered_three_character_query = filtered_three_character_query.where(
            sa.or_(
                filtered_three_character_clause,
                three_character_filtered_child_count_sq.c.filtered_child_count > 0,
            )
        )
    filtered_three_character_sq = filtered_three_character_query.subquery()
    chapter_filtered_child_count_sq = (
        sa.select(
            MasIcd1020192.parent_code.label("chapter_code"),
            sa.func.count(sa.distinct(MasIcd1020192.code)).label("filtered_child_count"),
        )
        .join(
            filtered_three_character_sq,
            filtered_three_character_sq.c.parent_code == MasIcd1020192.code,
        )
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level == "block",
        )
        .group_by(MasIcd1020192.parent_code)
        .subquery()
    )
    block_filtered_child_count_sq = (
        sa.select(
            filtered_three_character_sq.c.parent_code.label("block_code"),
            sa.func.count().label("filtered_child_count"),
        )
        .group_by(filtered_three_character_sq.c.parent_code)
        .subquery()
    )
    query = (
        sa.select(
            MasIcd1020192,
            child_count_sq.c.child_count,
            block_status_sq.c.direct_three_character_total,
            block_status_sq.c.direct_three_character_selectable,
            block_status_sq.c.direct_three_character_navigable,
            chapter_filtered_child_count_sq.c.filtered_child_count.label(
                "chapter_filtered_child_count"
            ),
            block_filtered_child_count_sq.c.filtered_child_count.label(
                "block_filtered_child_count"
            ),
            three_character_filtered_child_count_sq.c.filtered_child_count.label(
                "three_character_filtered_child_count"
            ),
            selectable_detailed_child_count_sq.c.selectable_detailed_child_count,
        )
        .outerjoin(child_count_sq, child_count_sq.c.parent_code == MasIcd1020192.code)
        .outerjoin(block_status_sq, block_status_sq.c.block_code == MasIcd1020192.code)
        .outerjoin(
            chapter_filtered_child_count_sq,
            chapter_filtered_child_count_sq.c.chapter_code == MasIcd1020192.code,
        )
        .outerjoin(
            block_filtered_child_count_sq,
            block_filtered_child_count_sq.c.block_code == MasIcd1020192.code,
        )
        .outerjoin(
            three_character_filtered_child_count_sq,
            three_character_filtered_child_count_sq.c.three_character_code
            == MasIcd1020192.code,
        )
        .outerjoin(
            selectable_detailed_child_count_sq,
            selectable_detailed_child_count_sq.c.three_character_code
            == MasIcd1020192.code,
        )
        .where(MasIcd1020192.is_active.is_(True))
        .order_by(MasIcd1020192.sort_order, MasIcd1020192.code)
    )
    if parent_code is None:
        query = query.where(MasIcd1020192.parent_code.is_(None))
    else:
        query = query.where(MasIcd1020192.parent_code == parent_code)
        parent = db.session.get(MasIcd1020192, parent_code)
        if parent is not None:
            if parent.semantic_level == "block":
                query = query.where(
                    sa.or_(
                        MasIcd1020192.semantic_level == "block",
                        _code_filter_clause(
                            MasIcd1020192,
                            coding_filter=coding_filter,
                            sex_filter=sex_filter,
                            age_filter=age_filter,
                        ),
                        three_character_filtered_child_count_sq.c.filtered_child_count
                        > 0,
                    )
                )
            elif parent.semantic_level == "three_character":
                query = _apply_code_filters(
                    query,
                    MasIcd1020192,
                    coding_filter=coding_filter,
                    sex_filter=sex_filter,
                    age_filter=age_filter,
                )

    rows = db.session.execute(query).all()
    block_stats = _block_descendant_stats(
        {
            row.code
            for (
                row,
                _child_count,
                _direct_total,
                _direct_selectable,
                _direct_navigable,
                _chapter_filtered_child_count,
                _block_filtered_child_count,
                _three_character_filtered_child_count,
                _selectable_detailed_child_count,
            ) in rows
            if row.semantic_level == "block"
        },
        coding_filter=coding_filter,
        sex_filter=sex_filter,
        age_filter=age_filter,
    )
    payload = []
    for (
        row,
        child_count,
        direct_total,
        direct_selectable,
        direct_navigable,
        chapter_filtered_child_count,
        block_filtered_child_count,
        three_character_filtered_child_count,
        selectable_detailed_child_count,
    ) in rows:
        effective_child_count = int(child_count or 0)
        if parent_code is None:
            effective_child_count = int(chapter_filtered_child_count or 0)
        elif row.semantic_level == "block":
            stats = block_stats.get(row.code)
            effective_child_count = (
                int(stats["filtered"]) if stats else int(block_filtered_child_count or 0)
            )
        elif row.semantic_level == "three_character":
            effective_child_count = int(three_character_filtered_child_count or 0)
        if row.semantic_level == "block" and row.code in block_stats:
            stats = block_stats[row.code]
            direct_total = stats["total"]
            direct_selectable = stats["selectable"]
            direct_navigable = stats["navigable"]
        filters_applied = (
            coding_filter != "any" or sex_filter != "any" or age_filter != "any"
        )
        if (
            filters_applied
            and row.semantic_level in {"chapter", "block"}
            and effective_child_count <= 0
        ):
            continue
        item = _serialize_row(row, child_count=effective_child_count)
        item["status_indicator"] = _status_indicator_for_row(
            row,
            direct_three_character_total=direct_total,
            direct_three_character_selectable=direct_selectable,
            direct_three_character_navigable=direct_navigable,
            selectable_detailed_child_count=selectable_detailed_child_count,
        )
        payload.append(item)
    return payload


def get_icd10_2019_2_node_details(code: str) -> dict | None:
    child_count = db.session.scalar(
        sa.select(sa.func.count())
        .select_from(MasIcd1020192)
        .where(
            MasIcd1020192.parent_code == code,
            MasIcd1020192.is_active.is_(True),
        )
    ) or 0
    selectable_detailed_child_count = db.session.scalar(
        sa.select(sa.func.count())
        .select_from(MasIcd1020192)
        .where(
            MasIcd1020192.parent_code == code,
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level == "detailed_code",
            MasIcd1020192.is_coding_selectable.is_(True),
        )
    ) or 0
    row = db.session.get(MasIcd1020192, code)
    if row is None or not row.is_active:
        return None

    ancestors: list[dict[str, str]] = []
    current_code = row.parent_code
    while current_code:
        ancestor = db.session.get(MasIcd1020192, current_code)
        if ancestor is None or not ancestor.is_active:
            break
        ancestors.append(
            {
                "code": ancestor.code,
                "title": ancestor.title,
                "semantic_level": ancestor.semantic_level,
            }
        )
        current_code = ancestor.parent_code
    ancestors.reverse()

    payload = _serialize_row(row, child_count=int(child_count))
    payload["status_indicator"] = _status_indicator_for_row(
        row,
        selectable_detailed_child_count=int(selectable_detailed_child_count),
    )
    payload["ancestors"] = ancestors
    return payload


def get_icd10_2019_2_policy_options() -> dict[str, list[str]]:
    return {
        "sex_selectable": list(SEX_SELECTABLE_OPTIONS),
        "age_group_selectable": list(AGE_GROUP_SELECTABLE_OPTIONS),
    }


def update_icd10_2019_2_policy(
    code: str,
    *,
    is_coding_selectable,
    sex_selectable,
    age_group_selectable,
    restriction_note,
) -> dict:
    row = db.session.get(MasIcd1020192, code)
    if row is None or not row.is_active:
        raise LookupError(f"ICD code not found: {code}")
    if row.semantic_level not in POLICY_EDITABLE_LEVELS:
        raise ValueError(
            "Policy fields are only editable for three-character and detailed ICD codes."
        )

    update = _validate_policy_update(
        is_coding_selectable=is_coding_selectable,
        sex_selectable=sex_selectable,
        age_group_selectable=age_group_selectable,
        restriction_note=restriction_note,
    )
    row.is_coding_selectable = update.is_coding_selectable
    row.sex_selectable = update.sex_selectable
    row.age_group_selectable = update.age_group_selectable
    row.restriction_note = update.restriction_note
    db.session.commit()
    return get_icd10_2019_2_node_details(code) or _serialize_row(row)


def export_icd10_2019_2_policy_json() -> dict:
    rows = db.session.scalars(
        sa.select(MasIcd1020192)
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
            sa.or_(
                MasIcd1020192.is_coding_selectable.is_not(None),
                MasIcd1020192.sex_selectable.is_not(None),
                MasIcd1020192.age_group_selectable.is_not(None),
            ),
        )
        .order_by(MasIcd1020192.sort_order, MasIcd1020192.code)
    ).all()

    items = [
        {
            "code": row.code,
            "title": row.title,
            "semantic_level": row.semantic_level,
            "chapter_code": row.chapter_code,
            "chapter_title": row.chapter_title,
            "block_code": row.block_code,
            "block_title": row.block_title,
            "three_character_code": row.three_character_code,
            "three_character_title": row.three_character_title,
            "is_coding_selectable": row.is_coding_selectable,
            "sex_selectable": row.sex_selectable,
            "age_group_selectable": row.age_group_selectable,
        }
        for row in rows
    ]
    return {
        "source_version": SOURCE_VERSION,
        "row_count": len(items),
        "items": items,
    }


def _format_xlsx_sheet(sheet) -> None:
    from openpyxl.styles import Font, PatternFill

    header_fill = PatternFill("solid", fgColor="D9EAF7")
    header_font = Font(bold=True)
    for cell in sheet[1]:
        cell.fill = header_fill
        cell.font = header_font
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    for column_cells in sheet.columns:
        values = [str(cell.value or "") for cell in column_cells[:100]]
        width = min(max(len(value) for value in values) + 2, 48)
        sheet.column_dimensions[column_cells[0].column_letter].width = width


def export_icd10_2019_2_policy_xlsx() -> bytes:
    rows = db.session.scalars(
        sa.select(MasIcd1020192)
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
        )
        .order_by(
            MasIcd1020192.chapter_code.asc(),
            MasIcd1020192.three_character_code.asc(),
            MasIcd1020192.code.asc(),
        )
    ).all()

    manual_override_rows = db.session.execute(
        sa.select(
            MapIcdCodBucket.icd_code,
            MasCodBucketScheme.scheme_name,
            MasCodBucketNode.node_label,
        )
        .select_from(MapIcdCodBucket)
        .join(
            MasCodBucketScheme,
            MasCodBucketScheme.scheme_id == MapIcdCodBucket.scheme_id,
        )
        .join(MasCodBucketNode, MasCodBucketNode.node_id == MapIcdCodBucket.node_id)
        .where(
            MapIcdCodBucket.is_active.is_(True),
            MapIcdCodBucket.icd_classification == "icd10",
            MapIcdCodBucket.match_type == "manual_override",
        )
        .order_by(
            MapIcdCodBucket.icd_code.asc(),
            MasCodBucketScheme.scheme_name.asc(),
            MasCodBucketNode.node_label.asc(),
        )
    ).mappings().all()
    manual_schemes_by_code: dict[str, list[str]] = {}
    manual_buckets_by_code: dict[str, list[str]] = {}
    for row in manual_override_rows:
        manual_schemes_by_code.setdefault(row["icd_code"], [])
        if row["scheme_name"] not in manual_schemes_by_code[row["icd_code"]]:
            manual_schemes_by_code[row["icd_code"]].append(row["scheme_name"])
        manual_buckets_by_code.setdefault(row["icd_code"], [])
        if row["node_label"] not in manual_buckets_by_code[row["icd_code"]]:
            manual_buckets_by_code[row["icd_code"]].append(row["node_label"])

    from openpyxl import Workbook

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "ICD10 Policy"
    headers = [
        "ICD Code",
        "ICD Title",
        "Semantic Level",
        "Chapter Code",
        "Chapter Title",
        "Block Code",
        "Block Title",
        "Three Character Code",
        "Coding Allowed",
        "Age Selectable",
        "Sex Selectable",
        "Policy Status",
        "Restriction Note",
        "COD Manual Override",
        "Manual Override Schemes",
        "Manual Override Buckets",
    ]
    sheet.append(headers)
    for row in rows:
        manual_schemes = manual_schemes_by_code.get(row.code, [])
        sheet.append(
            [
                row.code,
                row.title,
                row.semantic_level,
                row.chapter_code,
                row.chapter_title,
                row.block_code,
                row.block_title,
                row.three_character_code,
                "Yes" if row.is_coding_selectable else "No",
                row.age_group_selectable,
                row.sex_selectable,
                row.policy_status,
                row.restriction_note,
                "Yes" if manual_schemes else "No",
                "; ".join(manual_schemes),
                "; ".join(manual_buckets_by_code.get(row.code, [])),
            ]
        )

    _format_xlsx_sheet(sheet)
    buffer = BytesIO()
    workbook.save(buffer)
    return buffer.getvalue()


def is_icd10_catalogue_code(code: str | None) -> bool:
    """Whether ``code`` is an active ICD-10 2019 catalogue code (primary-key lookup).

    The final COD quick picks hide SmartVA's ICD-10 button for a code that is
    not in the catalogue (docs/policy/final-cod-quick-picks.md, digitva-2k8rz).
    """
    text = code.strip().upper() if isinstance(code, str) else ""
    if not text or text == "NAN":
        return False
    row = db.session.get(MasIcd1020192, text)
    return bool(row and row.is_active)


def search_icd10_2019_2_coding_choices(va_sid: str, query: str) -> list[dict[str, str | bool | None]]:
    """Search selectable ICD-10 codes for one death's COD box.

    Resolves the submission's age/sex policy, then delegates to
    ``search_icd10_2019_2_coding_choices_for_policy``.
    """
    context = coding_context_for_submission(va_sid)
    if context is None:
        raise LookupError(f"Submission not found: {va_sid}")
    return search_icd10_2019_2_coding_choices_for_policy(
        query, age_group=context["age_group"], sex=context["sex"]
    )


def search_icd10_2019_2_coding_choices_for_policy(
    query: str, *, age_group: str | None, sex: str | None
) -> list[dict[str, str | bool | None]]:
    """Search selectable ICD-10 codes against an explicit age/sex policy.

    Lexical results are authoritative; matches from the admin-managed search
    vocabulary (``mas_icd_search_terms``) are prepended and flagged, resolved
    through the same policy filters (docs/policy/icd-coding-search-vocabulary.md).
    Shared by the coding screen (``search_icd10_2019_2_coding_choices``, keyed
    off a submission) and the help-page search demo, which has no va_sid.
    """
    normalized_query = _normalize_query(query)
    if len(normalized_query) < _CODING_ICD_MIN_QUERY_LEN:
        return []

    context = {"age_group": age_group, "sex": sex}

    lower_code = sa.func.lower(MasIcd1020192.code)
    lower_title = sa.func.lower(MasIcd1020192.title)
    display_expr = sa.func.concat(MasIcd1020192.code, sa.literal(" "), MasIcd1020192.title)

    # Spelling fold (UK/US) and hyphen forms OR-ed in; every variant ranks
    # at the same band as the typed query.
    match_clause, rank_expr = spelling_like_clauses(
        (lower_code, lower_title, sa.func.lower(display_expr)),
        spelling_variants(normalized_query),
    )

    rows = db.session.scalars(
        sa.select(MasIcd1020192)
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
            coding_policy_clause(
                MasIcd1020192,
                age_group=context["age_group"],
                sex=context["sex"],
            ),
            match_clause,
        )
        .order_by(rank_expr, MasIcd1020192.sort_order, MasIcd1020192.code)
        .limit(_CODING_ICD_MAX_RESULTS)
    ).all()

    lexical_results = [
        {
            "icd_code": row.code,
            "icd_to_display": f"{row.code} {row.title}",
            "title": row.title,
            "semantic_level": row.semantic_level,
            "is_detailed_code": row.is_detailed_code,
            "three_character_code": row.three_character_code,
            "tier": result_tier(
                code=row.code, title=row.title, normalized_query=normalized_query
            ),
        }
        for row in rows
    ]
    # digitva-wqc: re-rank the already-fetched rows so a focused tier
    # (word-boundary/qualifier-stripped match, computed above) lists
    # before an expanded one, ties within focused broken by exact-code
    # match then by final-COD frequency (owner decision 2026-09-27); a
    # stable sort keeps SQL's own ordering within any remaining tie. This
    # never changes WHICH rows SQL fetched.
    rank_focused_by_frequency(lexical_results, normalized_query)
    # Clinician shorthand (MI, CVA, Kochs) shares no substring with any ICD
    # title, so the lexical pass alone never reaches it. Vocabulary matches
    # rank first, on top of the capped lexical list: a vocabulary hit never
    # pushes a title match out (vocabulary links per term are a handful).
    merged = merge_vocabulary_results(
        lexical_results,
        _resolve_vocabulary_links_icd10(
            vocabulary_matches(query, classification=CLASSIFICATION_ICD10), context
        ),
    )
    if merged or len(normalized_query) < FUZZY_MIN_QUERY_LEN:
        return merged
    # digitva-1ht: typo-tolerant fallback, only when the normal search for
    # this query found nothing at all.
    return merge_vocabulary_results(
        _fuzzy_title_icd10_hits(normalized_query, context),
        _resolve_vocabulary_links_icd10(
            fuzzy_vocabulary_matches(query, classification=CLASSIFICATION_ICD10),
            context,
            fuzzy=True,
        ),
    )


def excluded_icd10_2019_2_matches(
    query: str, *, age_group: str | None, sex: str | None, selectable_count: int
) -> dict | None:
    """Policy-excluded lexical matches for ``query`` (digitva-e5j), or None.

    Only asked when the selectable results do not fill a page; the rows are
    reported, never offered. See ``policy_excluded_matches``.
    """
    normalized_query = _normalize_query(query)
    if len(normalized_query) < _CODING_ICD_MIN_QUERY_LEN or selectable_count >= _CODING_ICD_MAX_RESULTS:
        return None
    lower_code = sa.func.lower(MasIcd1020192.code)
    lower_title = sa.func.lower(MasIcd1020192.title)
    display_expr = sa.func.concat(MasIcd1020192.code, sa.literal(" "), MasIcd1020192.title)
    match_clause, rank_expr = spelling_like_clauses(
        (lower_code, lower_title, sa.func.lower(display_expr)),
        spelling_variants(normalized_query),
    )
    return policy_excluded_matches(
        MasIcd1020192,
        (
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
            match_clause,
        ),
        (rank_expr, MasIcd1020192.sort_order, MasIcd1020192.code),
        age_group=age_group,
        sex=sex,
    )


def _resolve_vocabulary_links_icd10(
    links: list[dict], context: dict, *, fuzzy: bool = False
) -> list[dict]:
    """Vocabulary links resolved through the same catalogue filters the
    lexical search applies (active, policy-editable level, age and sex
    policy). A target the policy filters out for this death contributes
    nothing — the vocabulary never bypasses coding policy. Shared by the
    exact vocabulary lookup and the fuzzy fallback (digitva-1ht)."""
    if not links:
        return []
    rows_by_code = {
        row.code: row
        for row in db.session.scalars(
            sa.select(MasIcd1020192).where(
                MasIcd1020192.code.in_([link["icd_code"] for link in links]),
                MasIcd1020192.is_active.is_(True),
                MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
                coding_policy_clause(
                    MasIcd1020192,
                    age_group=context["age_group"],
                    sex=context["sex"],
                ),
            )
        )
    }
    results = []
    for link in links:
        row = rows_by_code.get(link["icd_code"])
        if row is None:
            continue
        result = {
            "icd_code": row.code,
            "icd_to_display": f"{link['term']} — {row.code} {row.title}",
            "title": row.title,
            "semantic_level": row.semantic_level,
            "is_detailed_code": row.is_detailed_code,
            "three_character_code": row.three_character_code,
            "vocabulary": True,
            "tier": RESULT_TIER_FOCUSED,
        }
        if fuzzy:
            result["fuzzy"] = True
        results.append(result)
    return results


def _fuzzy_title_icd10_hits(normalized_query: str, context: dict) -> list[dict]:
    """pg_trgm word-similarity fallback over titles (digitva-1ht): runs only
    when the normal lexical + vocabulary search for this query is empty.
    Uses the ``<%`` word-similarity operator (indexable on the title side,
    ``ix_mas_icd10_2019_2_title_trgm``) so a catalogue-wide scan stays cheap;
    the default ``pg_trgm.word_similarity_threshold`` (0.6) is the cut."""
    lower_title = sa.func.lower(MasIcd1020192.title)
    similarity = sa.func.word_similarity(normalized_query, lower_title)
    rows = db.session.scalars(
        sa.select(MasIcd1020192)
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
            coding_policy_clause(
                MasIcd1020192,
                age_group=context["age_group"],
                sex=context["sex"],
            ),
            sa.literal(normalized_query).op("<%")(lower_title),
        )
        .order_by(similarity.desc())
        .limit(_CODING_ICD_MAX_RESULTS)
    ).all()
    return [
        {
            "icd_code": row.code,
            "icd_to_display": f"{row.code} {row.title}",
            "title": row.title,
            "semantic_level": row.semantic_level,
            "is_detailed_code": row.is_detailed_code,
            "three_character_code": row.three_character_code,
            "tier": RESULT_TIER_EXPANDED,
            "fuzzy": True,
        }
        for row in rows
    ]


def list_icd10_2019_2_coding_detailed_children(
    va_sid: str, parent_code: str
) -> list[dict[str, str | bool | None]]:
    context = coding_context_for_submission(va_sid)
    if context is None:
        raise LookupError(f"Submission not found: {va_sid}")

    rows = db.session.scalars(
        sa.select(MasIcd1020192)
        .where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.parent_code == parent_code,
            MasIcd1020192.semantic_level == "detailed_code",
            coding_policy_clause(
                MasIcd1020192,
                age_group=context["age_group"],
                sex=context["sex"],
            ),
        )
        .order_by(MasIcd1020192.sort_order, MasIcd1020192.code)
    ).all()

    return [
        {
            "icd_code": row.code,
            "icd_to_display": f"{row.code} {row.title}",
            "title": row.title,
            "semantic_level": row.semantic_level,
            "is_detailed_code": row.is_detailed_code,
            "three_character_code": row.three_character_code,
        }
        for row in rows
    ]


def import_icd10_2019_2_policy_json(payload: str | bytes | dict) -> Icd1020192PolicyImportResult:
    if isinstance(payload, (str, bytes)):
        try:
            data = json.loads(payload)
        except json.JSONDecodeError as exc:
            raise ValueError("Policy import file is not valid JSON.") from exc
    elif isinstance(payload, dict):
        data = payload
    else:
        raise ValueError("Policy import payload must be JSON.")

    items = data.get("items")
    if not isinstance(items, list):
        raise ValueError("Policy import JSON must include an items array.")

    seen_codes: set[str] = set()
    updates_by_code: dict[str, Icd1020192PolicyUpdate] = {}
    skipped_items: list[dict[str, str]] = []

    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Each policy import item must be an object.")
        code = _optional_text(item.get("code", ""))
        if not code:
            raise ValueError("Each policy import item must include a code.")
        if code in seen_codes:
            skipped_items.append(
                {
                    "code": code,
                    "reason": "duplicate_code",
                }
            )
            continue
        seen_codes.add(code)
        try:
            updates_by_code[code] = _validate_policy_update(
                is_coding_selectable=item.get("is_coding_selectable"),
                sex_selectable=item.get("sex_selectable"),
                age_group_selectable=item.get("age_group_selectable"),
                restriction_note=item.get("restriction_note"),
            )
        except ValueError:
            skipped_items.append(
                {
                    "code": code,
                    "reason": "invalid_policy_values",
                }
            )

    rows = db.session.scalars(
        sa.select(MasIcd1020192).where(
            MasIcd1020192.is_active.is_(True),
            MasIcd1020192.semantic_level.in_(tuple(POLICY_EDITABLE_LEVELS)),
        )
    ).all()
    row_map = {row.code: row for row in rows}

    updated_items = 0
    imported_codes: set[str] = set()
    for code, update in updates_by_code.items():
        row = row_map.get(code)
        if row is None:
            skipped_items.append(
                {
                    "code": code,
                    "reason": "unknown_or_non_editable_code",
                }
            )
            continue

        changed = False
        if row.is_coding_selectable != update.is_coding_selectable:
            row.is_coding_selectable = update.is_coding_selectable
            changed = True
        if row.sex_selectable != update.sex_selectable:
            row.sex_selectable = update.sex_selectable
            changed = True
        if row.age_group_selectable != update.age_group_selectable:
            row.age_group_selectable = update.age_group_selectable
            changed = True
        if row.restriction_note != update.restriction_note:
            row.restriction_note = update.restriction_note
            changed = True
        if changed:
            updated_items += 1
        imported_codes.add(code)

    reset_items = 0
    for row in rows:
        if row.code in imported_codes:
            continue
        changed = False
        if row.is_coding_selectable is not False:
            row.is_coding_selectable = False
            changed = True
        if row.sex_selectable is not None:
            row.sex_selectable = None
            changed = True
        if row.age_group_selectable is not None:
            row.age_group_selectable = None
            changed = True
        if row.restriction_note is not None:
            row.restriction_note = None
            changed = True
        if changed:
            reset_items += 1

    db.session.commit()
    return Icd1020192PolicyImportResult(
        total_items=len(items),
        updated_items=updated_items,
        reset_items=reset_items,
        skipped_items=skipped_items,
    )


@dataclass(frozen=True)
class Icd1020192OverridesResult:
    changed: list[dict]
    missing: list[str]
    counts: dict[str, int]


def _read_allowability_overrides(path: Path) -> list[dict]:
    """Parse and validate the overrides CSV; ValueError names the offending row."""
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    parsed = []
    for number, raw in enumerate(rows, start=2):
        where = f"{path.name} line {number}"
        match = (raw.get("match") or "").strip()
        code = (raw.get("code") or "").strip()
        if match not in ("code", "family"):
            raise ValueError(f"{where}: unknown match type {match!r}.")
        if not code:
            raise ValueError(f"{where}: missing code.")
        try:
            values = {
                "is_coding_selectable": _parse_bool(raw.get("is_coding_selectable") or ""),
                "sex_selectable": _optional_text(raw.get("sex_selectable") or ""),
                "age_group_selectable": _optional_text(raw.get("age_group_selectable") or ""),
            }
        except ValueError as exc:
            raise ValueError(f"{where} ({code}): {exc}") from exc
        if values["sex_selectable"] not in (None, *SEX_SELECTABLE_OPTIONS):
            raise ValueError(f"{where} ({code}): invalid sex_selectable {values['sex_selectable']!r}.")
        if values["age_group_selectable"] not in (None, *AGE_GROUP_SELECTABLE_OPTIONS):
            raise ValueError(
                f"{where} ({code}): invalid age_group_selectable {values['age_group_selectable']!r}."
            )
        provenance = {key: (raw.get(key) or "").strip() for key in ("decision", "decided_on", "bead", "note")}
        parsed.append({"match": match, "code": code, **values, **provenance})
    return parsed


def read_allowability_overrides(path: Path | str = DEFAULT_ICD10_ALLOWABILITY_OVERRIDES_PATH) -> list[dict]:
    """Public reader of the overrides CSV (same validation as the apply)."""
    return _read_allowability_overrides(Path(path))


def apply_icd10_2019_2_allowability_overrides(
    path: Path | str = DEFAULT_ICD10_ALLOWABILITY_OVERRIDES_PATH,
) -> Icd1020192OverridesResult:
    """Re-apply DigitVA's allowability decisions on top of the imported policy.

    Sets only the non-blank fields a row lists, only where the stored value
    differs, so a rerun changes nothing. One transaction. Returns every
    changed field with its previous value, and the codes/families that match
    no catalogue row. A malformed CSV raises ValueError before any write.
    """
    overrides = _read_allowability_overrides(Path(path))
    exact = [o["code"] for o in overrides if o["match"] == "code"]
    families = [o["code"] for o in overrides if o["match"] == "family"]
    try:
        rows = db.session.scalars(
            sa.select(MasIcd1020192).where(
                sa.or_(
                    MasIcd1020192.code.in_(exact),
                    MasIcd1020192.three_character_code.in_(families),
                )
            )
        ).all()
        by_code = {row.code: row for row in rows}
        by_family: dict[str, list[MasIcd1020192]] = {}
        for row in rows:
            by_family.setdefault(row.three_character_code, []).append(row)

        changed: list[dict] = []
        missing: list[str] = []
        now = datetime.now(UTC)
        touched: set[str] = set()
        for override in overrides:
            if override["match"] == "code":
                targets = [by_code[override["code"]]] if override["code"] in by_code else []
            else:
                targets = by_family.get(override["code"], [])
            if not targets:
                missing.append(override["code"])
                continue
            for row in targets:
                for field in _OVERRIDE_FIELDS:
                    after = override[field]
                    before = getattr(row, field)
                    if after is None or before == after:
                        continue
                    setattr(row, field, after)
                    touched.add(row.code)
                    changed.append({"code": row.code, "field": field, "before": before, "after": after})
                if row.code in touched:
                    row.updated_at = now
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    counts = {
        "overrides": len(overrides),
        "rows_changed": len(touched),
        "fields_changed": len(changed),
        "missing": len(missing),
    }
    log.info("ICD-10 allowability overrides applied: %s", counts)
    return Icd1020192OverridesResult(changed=changed, missing=missing, counts=counts)
