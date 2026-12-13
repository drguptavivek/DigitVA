"""``flask instrument-translations`` — manage a standard instrument's languages.

Importing a language's questionnaire source is an **operator step**, not a
migration: it is a reviewed one-time activity, the import is re-runnable
against any readable workbook, and a migration that read one would pin a
historical revision to today's files. See docs/current-state/cli-reference.md.
"""

import json
import os
import re
import uuid
from datetime import UTC, datetime
from pathlib import Path

import click
import sqlalchemy as sa

from app import db
from app.models import VaStatuses
from app.models.mas_instrument_locales import (
    LIFECYCLE_APPROVED,
    SOURCE_EDITED,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
    MapInstrumentTranslations,
    MasInstrumentLocales,
)
from app.models.va_users import VaUsers
from app.services.instrument_translation_merge import (
    HUMAN_UNCONFIRMED_REASON,
    merge_rows,
    read_snapshot,
)
from app.services.instrument_translation_pdf import (
    PDF_ORIENTATIONS,
    PDF_SECTIONS,
    pdf_filename,
    render_instrument_pdf,
)
from app.services.instrument_translation_service import (
    BASE_INSTRUMENT_CODE,
    BASE_LOCALE,
    LIFECYCLE_STATES,
    InstrumentTranslationError,
    export_translations,
    export_xliff,
    import_translations,
    import_xliff,
    locale_status,
    reference_item_extensions,
    set_locale_active,
    set_locale_lifecycle_state,
    update_string,
)
from app.services.instrument_translation_source_catalog import bootstrap_missing_sources


@click.group("instrument-translations")
def instrument_translations_group():
    """Instrument display-language commands."""


def _fail(exc: InstrumentTranslationError) -> None:
    raise click.ClickException(str(exc))


def _resolve_approver(
    raw: str, flag: str = "--approved-by", *, require_active_admin: bool = False
) -> uuid.UUID:
    """A CLI-supplied user id or email, resolved to a ``va_users.user_id``.

    The CLI has no logged-in session, so approving from here requires the
    operator to name who is approving -- ``--approved-by`` is required for the
    'approved' transition (not optional/NULL): an approval with no recorded
    approver would defeat the point of the approval gate this bead adds.

    ``flag`` names the option in error messages. ``require_active_admin`` is for
    ``--actor`` of writes that are served at once (apply-corrections, merge-rows):
    the named user must be an active administrator.
    """
    value = (raw or "").strip()
    if not value:
        raise click.ClickException(
            f"{flag} is required"
            + (" to approve a locale" if flag == "--approved-by" else "")
            + ": name the "
            + ("approving administrator" if flag == "--approved-by" else "administrator making the change")
            + " by user id or email."
        )
    try:
        user_id = uuid.UUID(value)
        user = db.session.get(VaUsers, user_id)
    except ValueError:
        user = db.session.scalar(
            sa.select(VaUsers).where(sa.func.lower(VaUsers.email) == value.lower())
        )
    if user is None:
        raise click.ClickException(f"No DigitVA user found for {flag} {value!r}.")
    if require_active_admin and (user.user_status != VaStatuses.active or not user.is_admin()):
        raise click.ClickException(f"{flag} must name an active administrator.")
    return user.user_id


@instrument_translations_group.command("import")
@click.argument("instrument_code")
@click.argument("locale")
@click.argument("workbook")
@click.option(
    "--cross-check",
    is_flag=True,
    default=False,
    help="Dry run: read the workbook and report, writing nothing.",
)
@click.option(
    "--language-name",
    default=None,
    help="Display name for a locale imported for the first time, when the "
    "workbook's own language column does not carry one.",
)
@click.option(
    "--acknowledge-demotion",
    is_flag=True,
    default=False,
    help="Required to import into an already-approved locale: it will be "
    "moved back to in_review and deactivated. Without this flag, importing "
    "into an approved locale is refused.",
)
def import_workbook(
    instrument_code, locale, workbook, cross_check, language_name, acknowledge_demotion
):
    """Import LOCALE for INSTRUMENT_CODE from WORKBOOK.

    Importing a questionnaire source is a reviewed one-time activity: any
    readable workbook is accepted for any locale. This never activates or
    deactivates the locale -- coverage is reported here but decides nothing;
    run ``activate`` explicitly once you are ready to serve it. Changing a
    translation already served is the admin string editor's job, not a
    re-import.

    Importing into a locale that is already ``approved`` demotes it back to
    ``in_review`` and deactivates it (decided 2026-09-20, digitva-dqh) --
    refused unless ``--acknowledge-demotion`` is passed.
    """
    try:
        report = import_translations(
            instrument_code, locale, workbook,
            cross_check=cross_check, language_name=language_name,
            acknowledge_demotion=acknowledge_demotion,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        _fail(exc)
    if cross_check:
        db.session.rollback()
    else:
        db.session.commit()
    click.echo(
        f"{report.instrument_code}/{report.locale_code} from {report.workbook}: "
        f"coverage={report.coverage:.1%} "
        f"({report.translated_items}/{report.reference_items} translatable items), "
        f"written={report.written}, kept_edited={report.kept_edited}, "
        f"missing={len(report.missing_from_workbook)}, "
        f"unknown={len(report.unknown_in_workbook)}"
    )
    click.echo(
        f"  labels={report.label_coverage:.1%} "
        f"({report.translated_labels}/{report.reference_labels} survey labels)"
    )
    click.echo(
        f"  notes={report.notes_coverage:.1%} "
        f"({report.translated_notes}/{report.reference_notes} "
        "guidance notes and constraint messages)"
    )
    for name, counts in sorted(report.extension_coverage.items()):
        total = counts["total"]
        pct = (counts["translated"] / total) if total else 0.0
        label_total = counts["label_total"]
        label_pct = (counts["label_translated"] / label_total) if label_total else 0.0
        click.echo(
            f"  {name}: {pct:.1%} ({counts['translated']}/{total}) -- "
            f"labels {label_pct:.1%} ({counts['label_translated']}/{label_total})"
        )
    if report.demoted:
        click.echo(
            f"  {locale} was approved; it has been moved back to in_review "
            "and deactivated pending re-approval."
        )
    if report.cross_check:
        click.echo("Cross-check only: nothing was written.")
    else:
        click.echo(
            "Locale is not activated by an import. Run "
            f"'instrument-translations activate {instrument_code} {locale}' "
            "when ready to serve it."
        )


@instrument_translations_group.command("import-missing-sources")
@click.argument("instrument_code", required=False, default=BASE_INSTRUMENT_CODE)
@click.option(
    "--cross-check",
    is_flag=True,
    default=False,
    help="Read and report eligible sources without writing translations.",
)
def import_missing_sources(instrument_code, cross_check):
    """Import documented sources missing from INSTRUMENT_CODE.

    Existing source-installed, edited, approved or active locales are skipped.
    The complete batch is committed only after every source succeeds; a source
    error rolls back the caller's transaction and exits nonzero.
    """
    try:
        report = bootstrap_missing_sources(instrument_code, cross_check=cross_check)
    except InstrumentTranslationError as exc:
        db.session.rollback()
        _fail(exc)
    except Exception:
        db.session.rollback()
        raise
    if cross_check:
        db.session.rollback()
    else:
        db.session.commit()
    click.echo(
        f"{report.instrument_code}: imported={len(report.imported)} "
        f"skipped={len(report.skipped)} written={report.written}"
        + (" (cross-check only)" if cross_check else "")
    )
    for row in report.locales:
        if row.status == "skipped":
            click.echo(f"  {row.locale_code}: skipped ({row.reason})")
        else:
            suffix = "" if cross_check else f" version={row.version}"
            click.echo(
                f"  {row.locale_code}: imported {row.workbook} "
                f"written={row.written}{suffix}"
            )


@instrument_translations_group.command("export")
@click.argument("instrument_code")
@click.argument("locale")
@click.option("--output", "output_path", default=None, help="Write to this file instead of stdout.")
def export(instrument_code, locale, output_path):
    """Write LOCALE's strings as the JSON the panel and the form read."""
    try:
        payload = export_translations(instrument_code, locale)
    except InstrumentTranslationError as exc:
        _fail(exc)
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    if output_path:
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(text)
        click.echo(f"Wrote {locale} version {payload['version']} to {output_path}")
    else:
        click.echo(text)


@instrument_translations_group.command("export-xliff")
@click.argument("instrument_code")
@click.argument("locale")
@click.option("--output", "output_path", default=None, help="Write to this file instead of stdout.")
def export_xliff_command(instrument_code, locale, output_path):
    """Write LOCALE as an XLIFF 2.0 document for a translator's CAT tool."""
    try:
        document = export_xliff(instrument_code, locale)
    except InstrumentTranslationError as exc:
        _fail(exc)
    if output_path:
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(document)
        click.echo(f"Wrote {locale} XLIFF to {output_path}")
    else:
        click.echo(document)


@instrument_translations_group.command("import-xliff")
@click.argument("instrument_code")
@click.argument("locale")
@click.argument("path", type=click.Path(exists=True, dir_okay=False))
@click.option(
    "--as",
    "mark_as",
    type=click.Choice([SOURCE_IMPORTED, SOURCE_EDITED]),
    default=SOURCE_IMPORTED,
    show_default=True,
    help="How the written rows are marked. 'edited' outranks a later workbook re-import.",
)
@click.option(
    "--acknowledge-demotion",
    is_flag=True,
    default=False,
    help="Required to import into an already-approved locale: it will be "
    "moved back to in_review and deactivated. Without this flag, importing "
    "into an approved locale is refused.",
)
def import_xliff_command(instrument_code, locale, path, mark_as, acknowledge_demotion):
    """Write the targets of the XLIFF 2.0 document at PATH back into LOCALE.

    Importing into a locale that is already ``approved`` demotes it back to
    ``in_review`` and deactivates it (decided 2026-09-20, digitva-dqh) --
    refused unless ``--acknowledge-demotion`` is passed.
    """
    with open(path, encoding="utf-8") as handle:
        document = handle.read()
    try:
        report = import_xliff(
            instrument_code, locale, document, mark_as=mark_as,
            acknowledge_demotion=acknowledge_demotion,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        _fail(exc)
    db.session.commit()
    click.echo(
        f"{report['instrument_code']}/{report['locale_code']} as {report['mark_as']}: "
        f"units={report['units']}, written={report['written']}, "
        f"unchanged={report['unchanged']}, kept_edited={report['kept_edited']}, "
        f"empty={report['skipped_empty']}, unknown={report['skipped_unknown_count']}, "
        f"too_long={report['skipped_too_long_count']}, version={report['version']}"
    )
    if report["demoted"]:
        click.echo(
            f"  {locale} was approved; it has been moved back to in_review "
            "and deactivated pending re-approval."
        )


@instrument_translations_group.command("activate")
@click.argument("instrument_code")
@click.argument("locale")
def activate(instrument_code, locale):
    """Serve LOCALE to forms."""
    try:
        result = set_locale_active(instrument_code, locale, True)
    except InstrumentTranslationError as exc:
        db.session.rollback()
        _fail(exc)
    db.session.commit()
    click.echo(f"{locale} active (coverage {result['coverage']:.1%}, version {result['version']}).")


@instrument_translations_group.command("deactivate")
@click.argument("instrument_code")
@click.argument("locale")
def deactivate(instrument_code, locale):
    """Stop serving LOCALE to forms."""
    try:
        set_locale_active(instrument_code, locale, False)
    except InstrumentTranslationError as exc:
        db.session.rollback()
        _fail(exc)
    db.session.commit()
    click.echo(f"{locale} deactivated.")


@instrument_translations_group.command("lifecycle")
@click.argument("instrument_code")
@click.argument("locale")
@click.argument("state", type=click.Choice(LIFECYCLE_STATES))
@click.option(
    "--approved-by", default=None,
    help="Required when STATE is 'approved': the approving administrator, "
    "by user id or email. Not recorded for 'draft' or 'in_review'.",
)
def lifecycle(instrument_code, locale, state, approved_by):
    """Move LOCALE to STATE (draft, in_review or approved).

    Only an 'approved' locale may be activated (see 'activate'). Leaving
    'approved' while a locale is still active is refused -- deactivate first.
    """
    actor_id = _resolve_approver(approved_by) if state == LIFECYCLE_APPROVED else None
    try:
        result = set_locale_lifecycle_state(
            instrument_code, locale, state, actor_id=actor_id,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        _fail(exc)
    db.session.commit()
    click.echo(
        f"{result['locale_code']} lifecycle_state={result['lifecycle_state']} "
        f"approved_by={result['approved_by_user_id']} approved_at={result['approved_at']}"
    )


@instrument_translations_group.command("status")
@click.option("--instrument-code", default=BASE_INSTRUMENT_CODE, show_default=True)
@click.option(
    "--extensions", is_flag=True, default=False,
    help="Also print each locale's per-extension (layer) coverage.",
)
def status(instrument_code, extensions):
    """Coverage, version, source and active flag for every locale.

    Coverage is informational: activation (the 'active' column) is a separate
    administrative action and is never decided by it.
    """
    try:
        rows = locale_status(instrument_code)
    except InstrumentTranslationError as exc:
        _fail(exc)
    click.echo(
        f"{'locale':<8}{'active':<8}{'lifecycle':<11}{'ver':<5}{'coverage':>9}  source"
    )
    for row in rows:
        coverage = f"{row['coverage']:.1%}"
        click.echo(
            f"{row['locale_code']:<8}"
            f"{('yes' if row['is_active'] else 'no'):<8}"
            f"{row['lifecycle_state']:<11}"
            f"{row['version']:<5}"
            f"{coverage:>9}  "
            f"labels {row['label_coverage']:.1%}  "
            f"notes {row['notes_coverage']:.1%}  "
            f"{row['source_document'] or '-'}"
        )
        if extensions:
            for name, counts in sorted(row.get("extension_coverage", {}).items()):
                click.echo(
                    f"    {name}: {counts['coverage']:.1%} "
                    f"({counts['translated']}/{counts['total']}) -- "
                    f"labels {counts['label_coverage']:.1%} "
                    f"({counts['label_translated']}/{counts['label_total']})"
                )


@instrument_translations_group.command("machine-translate")
@click.option("--locale", "locales", multiple=True, help="Limit to a locale; repeatable.")
@click.option("--dry-run", is_flag=True, help="Count what would be drafted; call no provider.")
@click.option("--limit", type=click.IntRange(min=1), default=None, help="At most N strings per locale.")
@click.option("--provider", type=click.Choice(["azure", "vertex", "anthropic"]), default=None,
              help="Machine provider for this run (default: MACHINE_TRANSLATION_PROVIDER).")
@click.option("--model", default=None, help="Model override for this run (vertex or anthropic).")
@click.option("--location", default=None, help="Vertex location for this run (default: VERTEX_LOCATION).")
def machine_translate(locales, dry_run, limit, provider, model, location):
    """Draft missing questionnaire strings by machine (never served until accepted)."""
    from app.services import instrument_translation_machine_job as job

    try:
        job.azure.validate_overrides(provider, model, location)
    except ValueError as exc:
        raise click.UsageError(str(exc))
    try:
        status = job.run(locales or None, dry_run=dry_run, limit=limit, overrides={
            "provider": provider, "model": model, "location": location})
    except (InstrumentTranslationError, job.AlreadyRunning, job.azure.NotConfigured) as exc:
        raise click.ClickException(str(exc))
    for code, counts in status["results"].items():
        click.echo(f"{code}: " + ", ".join(f"{k}={v}" for k, v in counts.items()))


@instrument_translations_group.command("fix-label-codes")
@click.argument("instrument_code", required=False, default=BASE_INSTRUMENT_CODE)
@click.option("--locale", default=None, help="Limit to one locale.")
@click.option("--apply", "apply_", is_flag=True, help="Write the fixes (default is a dry run).")
@click.option("--backup", "backup_path", default=None, type=click.Path(dir_okay=False),
              help="Required with --apply: new file receiving the prior values.")
@click.option("--restore", "restore_path", default=None, type=click.Path(exists=True, dir_okay=False),
              help="Undo a previous --apply from its backup file.")
def fix_label_codes(instrument_code, locale, apply_, backup_path, restore_path):
    """Correct case-only and mistyped (Id...) codes on translated labels.

    Rows showing another real question's code are only listed (digitva-fb5).
    """
    from app.services import translation_label_code_audit as audit

    if restore_path and apply_:
        raise click.UsageError("--restore and --apply cannot be combined.")
    try:
        if restore_path:
            result = audit.restore_from_snapshot(restore_path)
            db.session.commit()
            click.echo(f"restored={result['restored']} skipped={result['skipped']}")
            return
        result = audit.fix_code_only_labels(
            instrument_code, locale_code=locale, dry_run=not apply_, backup_path=backup_path
        )
        db.session.commit()
    except (InstrumentTranslationError, OSError) as exc:
        db.session.rollback()
        raise click.ClickException(str(exc))
    for item in result["rows"]:
        click.echo(f"{item['kind']}\t{item['locale']}\t{item['item_key']}\t{item['shown_code']}")
    click.echo(
        f"{'applied' if apply_ else 'dry-run'}: fixable={result['fixed']} "
        f"needs_review={result['needs_review']}"
    )


def init_app(app):
    app.cli.add_command(instrument_translations_group)


def classify_correction(current: str | None, before: str | None, after: str) -> str:
    """What ``apply-corrections`` does with one row: apply, already, or changed."""
    now = (current or "").strip() or None
    if now == after.strip():
        return "already"
    return "apply" if now == ((before or "").strip() or None) else "changed"


@instrument_translations_group.command("apply-corrections")
@click.argument("instrument_code")
@click.argument("corrections_file", type=click.Path(exists=True, dir_okay=False))
@click.option("--apply", "write", is_flag=True, help="Write the changes. Without it, only report (dry run).")
@click.option("--actor", default=None, help="User id or email recorded as the editor (required with --apply).")
def apply_corrections(instrument_code, corrections_file, write, actor):
    """Apply reviewed corrections (a JSON list with locale, item_kind, item_key,
    field, db_now, proposed) only where the stored text still equals db_now.

    Skips and reports a row someone changed since, so a newer edit is never
    overwritten. Safe to re-run: a row already at the proposed text is left alone.
    Each write goes through update_string, which logs the old and new text and
    records --actor as the editor. A row that fails is reported and the rest go on.
    """
    if write and not (actor or "").strip():
        raise click.ClickException("--actor is required with --apply: name the user making the edits.")
    actor_id = _resolve_approver(actor, "--actor", require_active_admin=True) if write else None
    with open(corrections_file, encoding="utf-8") as handle:
        rows = json.load(handle)
    counts = {"apply": 0, "already": 0, "changed": 0, "failed": 0}
    for row in rows:
        field = row.get("field", "label")
        label = f"{row['locale']}/{row['item_key']}"
        stored = db.session.get(
            MapInstrumentTranslations,
            (instrument_code.upper(), row["locale"], row["item_kind"], row["item_key"], field),
        )
        verdict = classify_correction(stored.text if stored else None, row.get("db_now"), row["proposed"])
        if verdict == "apply" and write:
            try:
                update_string(
                    instrument_code, row["locale"], item_kind=row["item_kind"],
                    item_key=row["item_key"], field=field, text=row["proposed"],
                    actor_id=actor_id,
                )
            except InstrumentTranslationError as exc:
                # update_string raises before it writes, so earlier rows stay pending.
                verdict = "failed"
                click.echo(f"FAILED  {label}: {exc}")
        counts[verdict] += 1
        if verdict != "failed":
            click.echo(f"{verdict.upper():8}{label}")
    if write:
        db.session.commit()
    click.echo(
        ("Applied " if write else "Dry run: would apply ")
        + f"{counts['apply']}, already {counts['already']}, skipped (changed since) "
        f"{counts['changed']}, failed {counts['failed']}."
    )


@instrument_translations_group.command("merge-rows")
@click.argument("instrument_code")
@click.argument("files", nargs=-1, required=True, type=click.Path(exists=True, dir_okay=False))
@click.option("--apply", "write", is_flag=True, help="Write the changes. Without it, only report (dry run).")
@click.option("--locale", "only", multiple=True, help="Merge only this locale (repeatable).")
@click.option("--actor", default=None, help="User id or email recorded as the editor (required with --apply).")
@click.option("--accept-human", is_flag=True,
              help="Apply human rows (imported/edited) from files whose header has taken_from.")
def merge_rows_command(instrument_code, files, write, only, actor, accept_human):
    """Merge snapshot FILES of translation rows into INSTRUMENT_CODE.

    Human text (imported/edited) beats machine text; a stored human row is never
    overwritten and machine text never replaces anything but a missing row. A
    locale the instrument lacks and an item the reference lacks are skipped, never
    created. Dry run by default; safe to re-run (a merged row reports "already").

    A human row is applied only with --accept-human and when its file's header
    names its origin (taken_from); else it is counted as skipped_human_unconfirmed.
    The dry run shows what --accept-human would apply.
    """
    if write and not (actor or "").strip():
        raise click.ClickException("--actor is required with --apply: name the user making the edits.")
    actor_id = _resolve_approver(actor, "--actor", require_active_admin=True) if write else None
    rows = []
    try:
        for path in files:
            rows.extend(read_snapshot(path))
        if only:
            rows = [r for r in rows if r["locale"] in only]
        if not rows:
            raise InstrumentTranslationError("No rows to merge after --locale.")
        # Human rows first so a machine draft in another file never lands in front of one.
        rows.sort(key=lambda r: r["source"] == SOURCE_MACHINE)
        result = merge_rows(
            instrument_code, rows, apply=write, actor_id=actor_id, accept_human=accept_human,
            files=[os.path.basename(p) for p in files],
        )
    except (InstrumentTranslationError, OSError, ValueError) as exc:
        db.session.rollback()
        raise click.ClickException(str(exc))
    if write:
        db.session.commit()
    click.echo(("Applied" if write else "Dry run: would apply") + f" to {instrument_code.upper()}:")
    for code, counts in result["locales"].items():
        click.echo(f"  {code}: " + ", ".join(f"{k}={v}" for k, v in counts.items() if v))
        if counts["skipped_human_unconfirmed"]:
            click.echo(f"    skipped_human_unconfirmed: {HUMAN_UNCONFIRMED_REASON}")
    if result["conflict_total"]:
        click.echo(
            "Conflicts (a different incoming human text against stored human text; "
            f"kept the stored): {result['conflict_total']} "
            f"(first {len(result['conflicts'])}):"
        )
        for c in result["conflicts"]:
            click.echo(f"  {c['locale']}/{c['item_key']}/{c['field']} (stored {c['stored_source']})")


@instrument_translations_group.command("export-rows")
@click.argument("instrument_code")
@click.argument("output_file", type=click.Path(dir_okay=False))
@click.option("--locale", "only", multiple=True, help="Export only this locale (repeatable).")
@click.option("--source", type=click.Choice(["machine", "human", "all"]), default="all",
              show_default=True, help="human = imported or edited.")
@click.option("--extensions-only", is_flag=True, help="Only items that belong to a layer extension.")
@click.option("--taken-from", default="dev", show_default=True,
              help="Origin label written to the header; merge-rows --accept-human needs it.")
def export_rows_command(instrument_code, output_file, only, source, extensions_only, taken_from):
    """Write translation rows as a snapshot file that merge-rows reads back.

    Questionnaire text only, sorted so two exports diff cleanly.
    """
    taken_from = taken_from.strip()
    if not re.fullmatch(r"[A-Za-z0-9 _-]{1,40}", taken_from):
        raise click.ClickException(
            "--taken-from must be 1-40 characters: letters, digits, space, dash, underscore."
        )
    instrument_code = instrument_code.strip().upper()
    query = sa.select(MapInstrumentTranslations).where(
        MapInstrumentTranslations.instrument_code == instrument_code
    )
    if only:
        query = query.where(MapInstrumentTranslations.locale_code.in_(only))
    if source == "machine":
        query = query.where(MapInstrumentTranslations.source == SOURCE_MACHINE)
    elif source == "human":
        query = query.where(MapInstrumentTranslations.source.in_([SOURCE_IMPORTED, SOURCE_EDITED]))
    extensions = reference_item_extensions(instrument_code) if extensions_only else None
    rows = [
        {"locale": r.locale_code, "item_kind": r.item_kind, "item_key": r.item_key,
         "field": r.field, "text": r.text, "source": r.source}
        for r in db.session.scalars(query)
        if not extensions or extensions.get((r.item_kind, r.item_key, r.field))
    ]
    rows.sort(key=lambda r: (r["locale"], r["item_kind"], r["item_key"], r["field"]))
    scope = f"source={source}" + ("; extension items only" if extensions_only else "")
    if only:
        scope += "; locales " + ", ".join(sorted(only))
    document = {
        "instrument_code": instrument_code,
        "taken_from": taken_from,
        "taken_on": datetime.now(UTC).date().isoformat(),
        "scope": scope,
        "note": "Questionnaire text only; no submission or personal data. Load with "
        "merge-rows: human text beats machine text and never overwrites a different human row.",
        "rows": rows,
    }
    with open(output_file, "w", encoding="utf-8") as handle:
        json.dump(document, handle, ensure_ascii=False, indent=1)
        handle.write("\n")
    click.echo(f"Wrote {len(rows)} rows to {output_file}.")


@instrument_translations_group.command("export-pdf")
@click.argument("instrument_code")
@click.argument("locale", required=False)
@click.option(
    "--version",
    type=click.Choice(["published", "review", "both"]),
    default="both",
    show_default=True,
    help="Which version(s) to render: published, awaiting-approval review, or both.",
)
@click.option(
    "--out",
    "out_file",
    type=click.Path(dir_okay=False),
    default=None,
    help="Single output PDF file path (requires one locale and --version published|review).",
)
@click.option(
    "--out-dir",
    type=click.Path(file_okay=False),
    default=".",
    show_default=True,
    help="Directory to write generated PDFs into.",
)
@click.option(
    "--all-locales",
    is_flag=True,
    help="Render PDFs for every configured non-base locale of INSTRUMENT_CODE.",
)
@click.option("--include-guidance", is_flag=True, help="Include interviewer guidance notes.")
@click.option("--no-highlight", is_flag=True, help="Disable audit/QA issue highlighting.")
@click.option("--only-issues", is_flag=True, help="Include only items with issues or awaiting changes.")
@click.option(
    "--orientation",
    type=click.Choice(PDF_ORIENTATIONS),
    default="auto",
    show_default=True,
    help="Page orientation (auto uses portrait for published and landscape for review).",
)
@click.option(
    "--section",
    type=click.Choice(PDF_SECTIONS),
    default="all",
    show_default=True,
    help="Limit output to one part (who, social_autopsy, digitva_layers) or all.",
)
def export_pdf_command(
    instrument_code,
    locale,
    version,
    out_file,
    out_dir,
    all_locales,
    include_guidance,
    no_highlight,
    only_issues,
    orientation,
    section,
):
    """Render compact printable questionnaire review PDFs for one or all locales."""
    instrument_code = (instrument_code or "").strip().upper()
    if all_locales and locale:
        raise click.ClickException("Pass either LOCALE or --all-locales, not both.")
    if not all_locales and not locale:
        raise click.ClickException("Pass LOCALE or --all-locales.")

    if all_locales:
        locales = list(
            db.session.scalars(
                sa.select(MasInstrumentLocales.locale_code)
                .where(
                    MasInstrumentLocales.instrument_code == instrument_code,
                    MasInstrumentLocales.locale_code != BASE_LOCALE,
                )
                .order_by(MasInstrumentLocales.locale_code.asc())
            )
        )
        if not locales:
            raise click.ClickException(f"No locales configured for {instrument_code}.")
    else:
        locales = [locale.strip()]

    versions = ("published", "review") if version == "both" else (version,)
    if out_file and (len(locales) != 1 or len(versions) != 1):
        raise click.ClickException("--out requires a single locale and --version published|review.")

    dest_dir = Path(out_dir)
    if not out_file:
        dest_dir.mkdir(parents=True, exist_ok=True)

    for loc in locales:
        for ver in versions:
            try:
                pdf_bytes, summary = render_instrument_pdf(
                    instrument_code,
                    loc,
                    version=ver,
                    include_guidance=include_guidance,
                    highlight_issues=not no_highlight,
                    only_issues=only_issues,
                    orientation=orientation,
                    section=section,
                    include_suggestions=True,
                )
            except InstrumentTranslationError as exc:
                _fail(exc)

            target = Path(out_file) if out_file else (dest_dir / pdf_filename(instrument_code, loc, ver))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(pdf_bytes)
            sev = summary["severity_counts"]
            click.echo(
                f"Wrote {target} ({summary['pages']} pages, {summary['bytes']} bytes; "
                f"items={summary['total_blocks']}, flagged={summary['flagged_blocks']} "
                f"[high={sev['high']}, medium={sev['medium']}, draft={sev['draft']}, missing={sev['missing']}], "
                f"awaiting={summary['awaiting_blocks']})"
            )


@instrument_translations_group.command("batch-proposals-submit")
@click.argument("instrument_code")
@click.argument("locale")
@click.option(
    "--provider",
    type=click.Choice(("openai", "anthropic")),
    default="openai",
    show_default=True,
    help="Batch API provider (openai or anthropic).",
)
@click.option(
    "--scope",
    type=click.Choice(("instrument", "ui_screens", "all")),
    default="instrument",
    show_default=True,
    help="Which workbench tracks to pre-populate.",
)
@click.option(
    "--model",
    default=None,
    help="Model id override (default: gpt-6.2-sol for openai, claude-sonnet-5-5 for anthropic).",
)
@click.option(
    "--model-key",
    default=None,
    help="Cache key in map_translation_proposals (default: gpt for openai, sonnet for anthropic).",
)
@click.option("--force", is_flag=True, help="Rebuild requests even where cached proposals exist.")
@click.option("--dry-run", is_flag=True, help="Estimate request counts and Batch API cost without uploading.")
@click.option(
    "--out-dir",
    default="output/batch_proposals",
    show_default=True,
    help="Directory for batch manifests.",
)
def batch_proposals_submit_command(
    instrument_code,
    locale,
    provider,
    scope,
    model,
    model_key,
    force,
    dry_run,
    out_dir,
):
    """Build and submit an OpenAI or Anthropic Batch API proposal job for one locale (50% off standard)."""
    from app.services.machine_translation_service import MachineTranslationError
    from app.services.translation_batch_proposals import submit_batch

    try:
        res = submit_batch(
            instrument_code,
            locale,
            provider=provider,
            scope=scope,
            model=model,
            model_key=model_key,
            force=force,
            dry_run=dry_run,
            out_dir=out_dir,
        )
    except (InstrumentTranslationError, MachineTranslationError) as exc:
        raise click.ClickException(str(exc)) from exc

    click.echo(
        f"{res['instrument_code']}/{res['locale_code']} [{res['provider']}:{res['scope']}] {res['model']}: "
        f"requests={res['request_count']} fields={res['field_count']} skipped_cached={res['skipped_cached']} "
        f"est_in={res['estimated_input_tokens']} est_out={res['estimated_output_tokens']} "
        f"est_batch_cost=${res['estimated_batch_cost_usd']:.4f}"
    )
    if res.get("submitted"):
        click.echo(
            f"Submitted batch_id={res['batch_id']} status={res['status']} "
            f"manifest={res['manifest_path']}"
        )


@instrument_translations_group.command("batch-proposals-import")
@click.argument("batch_id")
@click.option("--manifest", "manifest_path", default=None, help="Explicit manifest JSON path.")
@click.option(
    "--out-dir",
    default="output/batch_proposals",
    show_default=True,
    help="Directory where batch manifests are stored.",
)
@click.option("--actor", default="", help="Optional admin email/UUID recorded on cached proposals.")
def batch_proposals_import_command(batch_id, manifest_path, out_dir, actor):
    """Poll OpenAI or Anthropic Batch BATCH_ID and import completed proposals into the workbench cache."""
    from app.services.machine_translation_service import MachineTranslationError
    from app.services.translation_batch_proposals import import_batch

    actor_id = _resolve_approver(actor, "--actor") if actor.strip() else None
    try:
        res = import_batch(
            batch_id,
            manifest_path=manifest_path,
            out_dir=out_dir,
            actor_id=actor_id,
        )
    except (InstrumentTranslationError, MachineTranslationError) as exc:
        raise click.ClickException(str(exc)) from exc

    if not res.get("imported"):
        click.echo(
            f"Batch {res['batch_id']} [{res.get('provider')}] status={res['status']} counts={res.get('request_counts')}"
        )
        return
    click.echo(
        f"Imported {res['batch_id']} ({res['provider']} {res['locale_code']} {res['model']}): "
        f"requests_ok={res['requests_ok']} requests_failed={res['requests_failed']} "
        f"saved={res['proposals_saved']} rejected={res['proposals_rejected']} "
        f"tokens=({res['prompt_tokens']} in [{res['cached_tokens']} cached] / {res['completion_tokens']} out) "
        f"cost=${res['actual_cost_usd']:.4f}"
    )


@instrument_translations_group.command("cli-proposals-export")
@click.argument("instrument_code")
@click.argument("locale")
@click.option(
    "--cli",
    type=click.Choice(("claude", "codex", "agy")),
    default="codex",
    show_default=True,
    help="Target subscription CLI runner (claude, codex, or agy).",
)
@click.option(
    "--scope",
    type=click.Choice(("instrument", "ui_screens", "all")),
    default="all",
    show_default=True,
    help="Which workbench tracks to include in the pack.",
)
@click.option(
    "--model",
    default=None,
    help="CLI model override (defaults: claude=sonnet, codex=gpt-6.2-sol, agy=gemini-4-carbon-low).",
)
@click.option(
    "--model-key",
    default=None,
    help="Cache key in map_translation_proposals (defaults: claude=sonnet, codex=gpt, agy=argon).",
)
@click.option("--chunk-items", default=25, show_default=True, type=int, help="Max items per CLI chunk.")
@click.option("--chunk-chars", default=3500, show_default=True, type=int, help="Max chars per CLI chunk.")
@click.option("--force", is_flag=True, help="Include fields even where cached proposals already exist.")
@click.option(
    "--out-dir",
    default="output/cli_proposals",
    show_default=True,
    help="Directory for exported pack JSON files.",
)
def cli_proposals_export_command(
    instrument_code,
    locale,
    cli,
    scope,
    model,
    model_key,
    chunk_items,
    chunk_chars,
    force,
    out_dir,
):
    """Export a cached host-CLI proposal pack JSON for ``scripts/run-cli-proposals.py``."""
    from app.services.translation_batch_proposals import export_cli_proposal_pack

    try:
        res = export_cli_proposal_pack(
            instrument_code,
            locale,
            cli=cli,
            scope=scope,
            model=model,
            model_key=model_key,
            chunk_items=chunk_items,
            chunk_chars=chunk_chars,
            force=force,
            out_dir=out_dir,
        )
    except InstrumentTranslationError as exc:
        raise click.ClickException(str(exc)) from exc

    click.echo(
        f"Exported {res['instrument_code']}/{res['locale_code']} [{res['cli']}:{res['scope']}] "
        f"{res['model']} (key={res['model_key']}): chunks={res['chunk_count']} "
        f"fields={res['field_count']} skipped_cached={res['skipped_cached']} "
        f"prefix_chars={res['static_system_prompt_chars']} -> {res['pack_path']}"
    )


@instrument_translations_group.command("cli-proposals-import")
@click.argument("pack_path")
@click.option(
    "--results",
    "results_path",
    default=None,
    help="Path to the runner JSONL output (defaults to sibling <pack>.results.jsonl).",
)
@click.option("--actor", default="", help="Optional admin email/UUID recorded on cached proposals.")
def cli_proposals_import_command(pack_path, results_path, actor):
    """Validate and import completed (or partial) host-CLI proposals into the Workbench cache."""
    from app.services.translation_batch_proposals import import_cli_proposal_pack

    actor_id = _resolve_approver(actor, "--actor") if actor.strip() else None
    try:
        res = import_cli_proposal_pack(pack_path, results_path=results_path, actor_id=actor_id)
    except InstrumentTranslationError as exc:
        raise click.ClickException(str(exc)) from exc

    click.echo(
        f"Imported {res['locale_code']} [{res['cli']} {res['model']} -> {res['model_key']}]: "
        f"chunks_ok={res['chunks_ok']}/{res['chunks_total']} "
        f"failed={res['chunks_failed']} missing={res['chunks_missing']} "
        f"saved={res['proposals_saved']} rejected={res['proposals_rejected']} "
        f"tokens=({res['input_tokens']} in [{res['cached_tokens']} cached, {res['cache_write_tokens']} write] / "
        f"{res['output_tokens']} out)"
    )
