"""CLI commands for targeted administrative data repairs."""

import csv
from decimal import Decimal
from types import SimpleNamespace

import click
import sqlalchemy as sa

from app import db
from app.models import (
    VaFinalAssessments,
    VaInitialAssessments,
    VaSmartvaResults,
    VaStatuses,
    VaSubmissions,
    VaSubmissionsAuditlog,
    VaUsers,
)


@click.group("repair")
def repair_group():
    """Administrative repair commands."""
    pass


@repair_group.command("reactivate-step1-after-final")
@click.option("--sid", default=None, help="Optional submission SID to repair.")
@click.option(
    "--limit",
    default=None,
    type=int,
    help="Optional maximum number of candidate rows to inspect.",
)
@click.option(
    "--apply/--dry-run",
    default=False,
    help="Apply the repair. Dry-run is the default.",
)
def reactivate_step1_after_final(sid, limit, apply):
    """Reactivate historical Step 1 rows deactivated by old final-COD behavior."""
    stmt = (
        sa.select(
            VaFinalAssessments.va_sid,
            VaFinalAssessments.source_initial_assessment_id,
            VaInitialAssessments.va_iniassess_id,
            VaInitialAssessments.va_iniassess_by,
            VaInitialAssessments.va_iniassess_status,
            VaInitialAssessments.va_immediate_cod,
            VaInitialAssessments.va_antecedent_cod,
        )
        .join(
            VaInitialAssessments,
            VaInitialAssessments.va_iniassess_id
            == VaFinalAssessments.source_initial_assessment_id,
        )
        .where(VaFinalAssessments.va_finassess_status == VaStatuses.active)
        .where(VaFinalAssessments.source_initial_assessment_id.is_not(None))
        .order_by(
            VaFinalAssessments.va_sid.asc(),
            VaFinalAssessments.va_finassess_createdat.desc(),
            VaFinalAssessments.va_finassess_id.desc(),
        )
    )
    if sid:
        stmt = stmt.where(VaFinalAssessments.va_sid == sid.strip())
    if limit is not None:
        stmt = stmt.limit(limit)

    rows = db.session.execute(stmt).mappings().all()
    if not rows:
        click.echo("No candidate Step 1 rows found.")
        return

    inspected = 0
    repaired = 0
    already_active = 0
    skipped_conflict = 0

    for row in rows:
        inspected += 1
        if row["va_iniassess_status"] == VaStatuses.active:
            already_active += 1
            click.echo(f"KEEP active {row['va_sid']} initial={row['va_iniassess_id']}")
            continue

        conflicting_active = db.session.scalar(
            sa.select(sa.func.count())
            .select_from(VaInitialAssessments)
            .where(VaInitialAssessments.va_sid == row["va_sid"])
            .where(VaInitialAssessments.va_iniassess_by == row["va_iniassess_by"])
            .where(VaInitialAssessments.va_iniassess_status == VaStatuses.active)
            .where(VaInitialAssessments.va_iniassess_id != row["va_iniassess_id"])
        )
        if conflicting_active:
            skipped_conflict += 1
            click.echo(
                f"SKIP conflict {row['va_sid']} initial={row['va_iniassess_id']} "
                f"active_by_same_user={conflicting_active}"
            )
            continue

        repaired += 1
        click.echo(
            f"{'REPAIR' if apply else 'WOULD REPAIR'} {row['va_sid']} "
            f"initial={row['va_iniassess_id']} "
            f"immediate={row['va_immediate_cod']} "
            f"antecedent={row['va_antecedent_cod']}"
        )
        if not apply:
            continue

        initial = db.session.get(VaInitialAssessments, row["va_iniassess_id"])
        if initial is None:
            skipped_conflict += 1
            click.echo(
                f"SKIP missing {row['va_sid']} initial={row['va_iniassess_id']}"
            )
            continue

        initial.va_iniassess_status = VaStatuses.active
        db.session.add(
            VaSubmissionsAuditlog(
                va_sid=row["va_sid"],
                va_audit_byrole="vaadmin",
                va_audit_by=None,
                va_audit_operation="u",
                va_audit_action="step1 reactivated after final cod repair",
                va_audit_entityid=initial.va_iniassess_id,
            )
        )

    if apply:
        db.session.commit()
    else:
        db.session.rollback()

    click.echo(
        "Summary: "
        f"inspected={inspected} "
        f"repaired={repaired} "
        f"already_active={already_active} "
        f"skipped_conflict={skipped_conflict} "
        f"mode={'apply' if apply else 'dry-run'}"
    )


_AGE_COLUMNS = (
    "va_deceased_age",
    "va_deceased_age_normalized_days",
    "va_deceased_age_normalized_years",
    "va_deceased_age_source",
)
_REPAIR_SETS = ("age", "smartva", "both")
_AGE_REPAIR_ACTION = "va_age_normalization_repaired"


def _read_repair_rows(path):
    """(sid, set) rows of the CSV; a missing column is a usage error."""
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not {"va_sid", "set"} <= set(reader.fieldnames or ()):
            raise click.ClickException("sids file needs header columns va_sid and set.")
        return [((row["va_sid"] or "").strip(), (row["set"] or "").strip().lower()) for row in reader]


def _is_missing(value):
    return value is None or (isinstance(value, Decimal) and value.is_nan())


def _active_smartva(va_sid):
    return db.session.scalar(
        sa.select(VaSmartvaResults)
        .where(VaSmartvaResults.va_sid == va_sid)
        .where(VaSmartvaResults.va_smartva_status == VaStatuses.active)
        .order_by(VaSmartvaResults.va_smartva_addedat.desc())
        .limit(1)
    )


def _smartva_text(result):
    if result is None:
        return "none"
    return f"id={result.va_smartva_id} age={result.va_smartva_age} cause1={result.va_smartva_cause1}"


def _cod_still_allowed(va_sid, values=None):
    """Whether the active final COD is selectable for the submission's age.

    With *values* (the four age columns as a dict) the check runs against them
    without flushing, so a dry run can answer for the new age. ICD-11 only: a
    final COD in another system reports as not checkable.
    """
    from app.services.icd11_mms_service import validate_icd11_mms_coding_value_for_submission
    from app.services.icd_coding_policy import AgeRestrictionConfirmationRequired

    cod = db.session.scalar(
        sa.select(VaFinalAssessments.va_conclusive_cod)
        .where(VaFinalAssessments.va_sid == va_sid)
        .where(VaFinalAssessments.va_finassess_status == VaStatuses.active)
        .order_by(VaFinalAssessments.va_finassess_createdat.desc())
        .limit(1)
    )
    if cod is None:
        return "no_final_cod"
    with db.session.no_autoflush:
        if values:
            submission = db.session.get(VaSubmissions, va_sid)
            for column, value in values.items():
                setattr(submission, column, value)
        try:
            validate_icd11_mms_coding_value_for_submission(va_sid, cod)
            return "allowed"
        except AgeRestrictionConfirmationRequired:
            return "age_restricted"
        except Exception as exc:  # a report, never a gate: lookup or WHO API errors must not block the age fix
            return f"not_checkable({type(exc).__name__})"


def _age_group(days, legacy_age):
    from app.services.icd_coding_policy import coding_age_group_for_submission

    if _is_missing(days) and isinstance(days, Decimal):
        return "nan"  # a stored NaN breaks the policy comparison
    return coding_age_group_for_submission(
        SimpleNamespace(
            va_deceased_age_normalized_days=days, va_deceased_age=legacy_age
        )
    )


@repair_group.command("age-and-smartva")
@click.option("--sids-file", required=True, type=click.Path(exists=True, dir_okay=False))
@click.option("--apply", "apply_", is_flag=True, help="Write. Dry run is the default.")
@click.option("--actor", default=None, help="Admin email recorded on the writes (required with --apply).")
@click.option("--backup-out", default=None, type=click.Path(dir_okay=False), help="Before-values CSV (required with --apply).")
def age_and_smartva(sids_file, apply_, actor, backup_out):
    """Repair stored age and/or regenerate SmartVA for the sids listed in a CSV.

    The CSV has columns va_sid and set (age, smartva or both). Age writes only
    the four age columns and never replaces a stored value with null or NaN;
    SmartVA is force-regenerated (admin only, owner approved 2026-12-12).
    """
    from app.services.smartva_service import generate_for_submission
    from app.services.submission_analytics_mv import refresh_submission_analytics_mv
    from app.services.submission_payload_version_service import (
        get_active_payload_version,
        joined_payload,
    )
    from app.services.who_age_normalization import normalize_who_2022_age

    actor_user = None
    if apply_:
        if not actor or not backup_out:
            raise click.ClickException("--apply requires --actor and --backup-out.")
    if actor:
        actor_user = db.session.scalar(
            sa.select(VaUsers).where(sa.func.lower(VaUsers.email) == actor.strip().lower())
        )
        if actor_user is None or actor_user.user_status != VaStatuses.active or not actor_user.is_admin():
            raise click.ClickException("--actor must be an active admin user.")

    counts = dict(age_changed=0, age_unchanged=0, age_refused=0, smartva_regenerated=0, smartva_failed=0, skipped=0)
    work = []
    seen = set()
    for va_sid, which in _read_repair_rows(sids_file):
        if which not in _REPAIR_SETS:
            click.echo(f"SKIP bad set {va_sid!r} set={which!r}")
        elif va_sid in seen:
            click.echo(f"SKIP duplicate {va_sid}")
        elif db.session.get(VaSubmissions, va_sid) is None:
            click.echo(f"SKIP unknown {va_sid}")
        else:
            seen.add(va_sid)
            work.append((va_sid, which))
            continue
        counts["skipped"] += 1

    if apply_ and work:
        with open(backup_out, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["va_sid", *_AGE_COLUMNS, "active_smartva_id"])
            for va_sid, _ in work:
                sub = db.session.get(VaSubmissions, va_sid)
                active = _active_smartva(va_sid)
                writer.writerow(
                    [va_sid, *(getattr(sub, c) for c in _AGE_COLUMNS), active.va_smartva_id if active else ""]
                )

    mode = "" if apply_ else "WOULD "
    for va_sid, which in work:
        if which in ("age", "both"):
            try:
                submission = db.session.get(VaSubmissions, va_sid)
                version = get_active_payload_version(va_sid)
                payload = joined_payload(version) if version else None
                if payload is None:
                    counts["skipped"] += 1
                    click.echo(f"SKIP no active payload {va_sid}")
                else:
                    new = normalize_who_2022_age(payload)
                    new_values = {
                        "va_deceased_age": new.legacy_age_years,
                        "va_deceased_age_normalized_days": new.normalized_age_days,
                        "va_deceased_age_normalized_years": new.normalized_age_years,
                        "va_deceased_age_source": new.normalized_age_source,
                    }
                    old_values = {c: getattr(submission, c) for c in _AGE_COLUMNS}
                    refused = [
                        c for c in _AGE_COLUMNS
                        if _is_missing(new_values[c]) and not _is_missing(old_values[c])
                    ]
                    old_days = old_values["va_deceased_age_normalized_days"]
                    new_days = new_values["va_deceased_age_normalized_days"]
                    if refused:
                        counts["age_refused"] += 1
                        click.echo(f"AGE REFUSED {va_sid} would null {','.join(refused)}")
                    elif new_values == old_values:
                        counts["age_unchanged"] += 1
                        click.echo(f"AGE UNCHANGED {va_sid}")
                    else:
                        counts["age_changed"] += 1
                        old_group = _age_group(old_days, old_values["va_deceased_age"])
                        new_group = _age_group(new_days, new_values["va_deceased_age"])
                        cod = _cod_still_allowed(va_sid, new_values)
                        click.echo(
                            f"{mode}AGE CHANGE {va_sid} days {old_days}->{new_days} "
                            f"group {old_group}->{new_group} final_cod={cod}"
                        )
                        if apply_:
                            for column, value in new_values.items():
                                setattr(submission, column, value)
                            db.session.add(
                                VaSubmissionsAuditlog(
                                    va_sid=va_sid,
                                    va_audit_byrole="vaadmin",
                                    va_audit_by=actor_user.user_id,
                                    va_audit_operation="u",
                                    va_audit_action=_AGE_REPAIR_ACTION,
                                    va_audit_note=f"normalized days {old_days} -> {new_days}",
                                )
                            )
                            db.session.commit()
                        else:
                            db.session.rollback()
            except Exception as exc:
                db.session.rollback()
                counts["skipped"] += 1
                click.echo(f"AGE ERROR {va_sid} {type(exc).__name__}; nothing written for this sid")

        if which in ("smartva", "both"):
            old = _active_smartva(va_sid)
            if not apply_:
                from app.services.smartva_service import is_confirmed_duplicate
                from app.services.workflow.state_store import get_submission_workflow_state

                click.echo(
                    f"WOULD SMARTVA regenerate {va_sid} current {_smartva_text(old)}"
                    f" state={get_submission_workflow_state(va_sid)}"
                    f" duplicate={is_confirmed_duplicate(va_sid)}"
                )
                continue
            try:
                generate_for_submission(
                    va_sid,
                    regenerate=True,
                    force=True,
                    requested_by=(str(actor_user.user_id), "vaadmin"),
                )
                db.session.expire_all()
                new_result = _active_smartva(va_sid)
            except Exception as exc:
                db.session.rollback()
                new_result = old
                click.echo(f"SMARTVA ERROR {va_sid} {type(exc).__name__}")
            if new_result is None or (old is not None and new_result.va_smartva_id == old.va_smartva_id):
                counts["smartva_failed"] += 1
                click.echo(f"SMARTVA FAILED {va_sid} kept {_smartva_text(old)}")
            else:
                counts["smartva_regenerated"] += 1
                click.echo(
                    f"SMARTVA REGENERATED {va_sid} old {_smartva_text(old)} | "
                    f"new {_smartva_text(new_result)} final_cod={_cod_still_allowed(va_sid)}"
                )

    if apply_ and (counts["age_changed"] or counts["smartva_regenerated"]):
        refresh_submission_analytics_mv()
        click.echo("Analytics MV refreshed.")
    click.echo(
        "Summary: "
        + " ".join(f"{k}={v}" for k, v in counts.items())
        + f" mode={'apply' if apply_ else 'dry-run'}"
    )


def init_app(app):
    """Register repair CLI commands with the Flask app."""
    app.cli.add_command(repair_group)
