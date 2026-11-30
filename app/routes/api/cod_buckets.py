"""COD bucket reporting API — /api/v1/cod-buckets/"""

from __future__ import annotations

import itertools
import uuid
from datetime import datetime

from flask import Blueprint, Response, jsonify, request, session, stream_with_context
from flask_login import current_user

from app import db
from app.decorators import export_required, role_required
from app.models import VaUsers
from app.routes.api.request_helpers import error as api_error
from app.services.cod_bucket_mapping_service import (
    aggregate_coded_submissions_by_bucket,
    default_reporting_scheme_code,
    iter_cod_bucket_reporting_csv,
    list_unmatched_coded_submission_icds_by_bucket,
    list_cod_bucket_schemes,
    summarize_cod_bucket_reporting_breakdowns,
    summarize_unmatched_coded_submissions_by_bucket,
)
from app.services.case_list_service import _jit_off
from app.services.data_management_service import (
    dm_grant_scope,
    dm_scoped_forms,
)

bp = Blueprint("cod_buckets_api", __name__)


def _cod_scope(user):
    """(forms, whole project-sites, unit subtree) this user may report on.

    A unit grant reaches a form, so its site shows among the forms, but it
    counts only the deaths routed into its subtree: the whole site is allowed
    through a project or project-site grant alone.
    """
    forms = dm_scoped_forms(user)
    pairs = {(row["project_id"], row["site_id"]) for row in forms}
    scope = dm_grant_scope(user, viewers=True)
    unit_ids = set()
    if scope.unit_grant_ids:
        pairs &= scope.active_pairs()
        # ponytail: the subtree is materialised once here because the
        # cod_bucket_mapping_service filters take an id set; pass the
        # subquery through if a district subtree ever gets large.
        unit_ids = set(db.session.scalars(scope.unit_subtree()).all())
    return forms, pairs, unit_ids


def _parse_iso_date(value: str | None):
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        raise _BadParam(f"Dates must be YYYY-MM-DD, got {value!r}.", "invalid_date") from None


class _BadParam(ValueError):
    def __init__(self, message: str, code: str):
        super().__init__(message)
        self.code = code


@bp.errorhandler(_BadParam)
def _bad_param(exc: _BadParam):
    return api_error(str(exc), exc.code, 400)


def _checked_scheme_code() -> str:
    """Requested scheme code (or the default); raises 400 when none, unknown
    or inactive (the reports know active schemes only)."""
    code = (request.args.get("scheme_code") or "").strip() or default_reporting_scheme_code()
    if not code:
        raise _BadParam("No active COD bucket scheme is configured.", "no_active_scheme")
    if code not in {scheme.scheme_code for scheme in list_cod_bucket_schemes() if scheme.is_active}:
        raise _BadParam("Unknown COD bucket scheme.", "unknown_scheme")
    return code


def _resolved_scope_user():
    """Prefer the explicit session user when computing per-user DM scope."""
    raw_user_id = session.get("_user_id")
    if raw_user_id:
        # get_id() is "<uuid>" or "<uuid>:<version>" — see VaUsers.get_id.
        raw_uid = str(raw_user_id).rpartition(":")[0] or str(raw_user_id)
        try:
            session_user_id = uuid.UUID(raw_uid)
        except (TypeError, ValueError):
            session_user_id = None
        if session_user_id is not None:
            session_user = db.session.get(VaUsers, session_user_id)
            if session_user is not None:
                return session_user
    return current_user


def _csv_response(chunks, filename_prefix: str) -> Response:
    """Stream *chunks* (an iterable of CSV text) as a download, BOM first."""
    filename = f"{filename_prefix}-{datetime.utcnow():%Y%m%d-%H%M%S}.csv"
    return Response(
        stream_with_context(itertools.chain(("\ufeff",), chunks)),
        content_type="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"',
        },
    )


@bp.get("/schemes")
@role_required("data_manager", "admin")
def schemes():
    rows = [
        {
            "scheme_code": scheme.scheme_code,
            "scheme_name": scheme.scheme_name,
            "mapping_version": scheme.mapping_version,
            "is_active": scheme.is_active,
            "source_path": scheme.source_path,
        }
        for scheme in list_cod_bucket_schemes()
        if scheme.is_active
    ]
    return jsonify({"data": rows})


@bp.get("/aggregates")
@role_required("data_manager", "admin")
def aggregates():
    forms, allowed_pairs, allowed_units = _cod_scope(_resolved_scope_user())
    form_ids = {row["form_id"] for row in forms}

    project_id = (request.args.get("project_id") or "").strip() or None
    site_id = (request.args.get("site_id") or "").strip() or None
    form_id = (request.args.get("form_id") or "").strip() or None
    gender = (request.args.get("gender") or "").strip() or None
    if form_id and form_id not in form_ids:
        return api_error("Form is outside your data-manager scope.", status_code=403)

    date_from = _parse_iso_date(request.args.get("date_from"))
    date_to = _parse_iso_date(request.args.get("date_to"))
    scheme_code = _checked_scheme_code()

    # JIT compiling the ICD-11 parent-chain CTE costs ~0.4 s per statement
    # against ~35 ms to run it, and each report issues ~18 of them.
    with _jit_off():
        rows = aggregate_coded_submissions_by_bucket(
            scheme_code=scheme_code,
            project_id=project_id,
            site_id=site_id,
            form_id=form_id,
            gender=gender,
            submission_date_from=date_from,
            submission_date_to=date_to,
            allowed_project_site_pairs=allowed_pairs,
            allowed_org_unit_ids=allowed_units,
            collapse_scope=True,
        )
        unmatched_rows = summarize_unmatched_coded_submissions_by_bucket(
            scheme_code=scheme_code,
            project_id=project_id,
            site_id=site_id,
            form_id=form_id,
            gender=gender,
            submission_date_from=date_from,
            submission_date_to=date_to,
            allowed_project_site_pairs=allowed_pairs,
            allowed_org_unit_ids=allowed_units,
            collapse_scope=True,
        )
        unmatched_icd_rows = list_unmatched_coded_submission_icds_by_bucket(
            scheme_code=scheme_code,
            project_id=project_id,
            site_id=site_id,
            form_id=form_id,
            gender=gender,
            submission_date_from=date_from,
            submission_date_to=date_to,
            allowed_project_site_pairs=allowed_pairs,
            allowed_org_unit_ids=allowed_units,
            collapse_scope=True,
        )
        reporting_breakdowns = summarize_cod_bucket_reporting_breakdowns(
            scheme_code=scheme_code,
            project_id=project_id,
            site_id=site_id,
            form_id=form_id,
            gender=gender,
            submission_date_from=date_from,
            submission_date_to=date_to,
            allowed_project_site_pairs=allowed_pairs,
            allowed_org_unit_ids=allowed_units,
            top_n=10,
        )
    return jsonify(
        {
            "data": rows,
            "summary": {
                "unmatched_by_age_scope": unmatched_rows,
                "unmatched_icd_breakdown": unmatched_icd_rows,
                "scheme_used": reporting_breakdowns["scheme_used"],
                "top_causes": reporting_breakdowns["top_causes"],
                "top_causes_by_age": reporting_breakdowns["top_causes_by_age"],
                "first_level_counts": reporting_breakdowns["first_level_counts"],
                "first_level_counts_by_age": reporting_breakdowns["first_level_counts_by_age"],
                "age_filters": reporting_breakdowns["age_filters"],
                "age_sex_distribution": reporting_breakdowns["age_sex_distribution"],
                "gender_distribution": reporting_breakdowns["gender_distribution"],
                "heatmap": reporting_breakdowns["heatmap"],
                "treemap": reporting_breakdowns["treemap"],
                "matched_total": reporting_breakdowns["matched_total"],
            },
            "filters": {
                "scheme_code": scheme_code,
                "project_id": project_id,
                "site_id": site_id,
                "form_id": form_id,
                "gender": gender,
                "date_from": request.args.get("date_from") or None,
                "date_to": request.args.get("date_to") or None,
            },
        }
    )


@bp.get("/export.csv")
@export_required()
@role_required("data_manager", "admin")
def export_csv():
    forms, allowed_pairs, allowed_units = _cod_scope(_resolved_scope_user())
    form_ids = {row["form_id"] for row in forms}

    project_id = (request.args.get("project_id") or "").strip() or None
    site_id = (request.args.get("site_id") or "").strip() or None
    form_id = (request.args.get("form_id") or "").strip() or None
    gender = (request.args.get("gender") or "").strip() or None
    if form_id and form_id not in form_ids:
        return api_error("Form is outside your data-manager scope.", status_code=403)

    date_from = _parse_iso_date(request.args.get("date_from"))
    date_to = _parse_iso_date(request.args.get("date_to"))
    scheme_code = _checked_scheme_code()

    chunks = iter_cod_bucket_reporting_csv(
        scheme_code=scheme_code,
        project_id=project_id,
        site_id=site_id,
        form_id=form_id,
        gender=gender,
        submission_date_from=date_from,
        submission_date_to=date_to,
        allowed_project_site_pairs=allowed_pairs,
        allowed_org_unit_ids=allowed_units,
    )
    return _csv_response(chunks, filename_prefix="cod-bucket-report")
