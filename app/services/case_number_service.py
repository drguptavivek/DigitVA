"""Case and interview numbers (docs/policy/case-numbers.md, bead digitva-awv5d).

A case number is ``<project_id>-<6+ digits>`` from the project's own sequence;
the register's ``unique_id`` holds it and ``death_number`` its digits. Each
submission carries its case's number and its place in the case
(``interview_seq``). A case a phone started offline also has the phone alias
``<device code>-<counter>``. Numbers are labels, never access keys.
"""
import logging

import sqlalchemy as sa
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import AuthDevice, VaDeathRegister, VaSubmissions
from app.models.map_case_number_aliases import (
    MapCaseNumberAlias,
    ensure_case_number_sequence,
    new_device_code,
)
from app.services.security_event_service import record_security_event

log = logging.getLogger(__name__)

#: Largest phone counter accepted; past it no alias is made.
PHONE_COUNTER_MAX = 999_999
_SEQ_TRIES = 5
BACKFILL_BATCH = 500


def format_case_number(project_id: str, number: int) -> str:
    return f"{project_id}-{int(number):06d}"


def allocate(project_id: str, connection=None) -> tuple[int, str]:
    """The next number of *project_id*: ``(digits, case number)``. ``nextval``
    holds no lock; a rolled-back caller leaves a gap, which is allowed.
    *connection* is a caller's own transaction (default: ``db.session``'s).

    Self-heal: a partial restore or a row copy can leave the sequence behind
    the project's data. A drawn number already in use (a register
    ``death_number`` or a submission ``case_number``, both index lookups)
    moves the sequence above the data and draws again."""
    connection = connection if connection is not None else db.session.connection()
    name = ensure_case_number_sequence(connection, project_id)
    for _ in range(_SEQ_TRIES):
        number = int(connection.execute(sa.text("SELECT nextval(CAST(:n AS regclass))"), {"n": name}).scalar_one())
        label = format_case_number(project_id, number)
        used = connection.execute(sa.text(
            "SELECT EXISTS (SELECT 1 FROM va_death_register WHERE project_id = :p AND death_number = :d)"
            " OR EXISTS (SELECT 1 FROM va_submissions WHERE case_number = :c)"),
            {"p": project_id, "d": number, "c": label}).scalar_one()
        if not used:
            return number, label
        log.warning("case number sequence behind its data, raised | project=%s", project_id)
        raise_sequence_above_max(project_id, connection)
    raise RuntimeError(f"Could not draw an unused case number for project {project_id}.")


def raise_sequence_above_max(project_id: str, connection=None) -> None:
    """Move *project_id*'s sequence above its highest number in use (never
    down): the register's ``death_number`` and the digits of the project's
    submissions' own ``<project_id>-<digits>`` numbers (interviews without a
    register row, numbered by the backfill)."""
    connection = connection if connection is not None else db.session.connection()
    name = ensure_case_number_sequence(connection, project_id)
    connection.execute(
        sa.text(
            f"SELECT setval(CAST(:n AS regclass), GREATEST("
            f"(SELECT coalesce(max(death_number), 0) FROM va_death_register WHERE project_id = :p),"
            f" (SELECT coalesce(max(substring(s.case_number FROM :start)::bigint), 0)"
            f"  FROM va_submissions s JOIN va_forms f ON f.form_id = s.va_form_id"
            f"  WHERE f.project_id = :p AND left(s.case_number, :plen) = :prefix"
            f"  AND substring(s.case_number FROM :start) ~ '^[0-9]{{1,18}}$'),"
            f" (SELECT last_value FROM {name}), 1))"
        ),
        {"n": name, "p": project_id, "prefix": f"{project_id}-", "plen": len(project_id) + 1,
         "start": len(project_id) + 2},
    )


def number_submission(submission: VaSubmissions, project_id: str, case_number: str | None = None) -> None:
    """Give a new *submission* its case number and the next ``interview_seq``
    of that case. Without *case_number* (no register row) the number is drawn
    from the project's sequence. A submission already numbered keeps its number
    (a revision updates the same row). Retries when another interview of the
    case takes the same place at once."""
    if submission.case_number is not None:
        return
    if case_number is None:
        _, case_number = allocate(project_id)
    db.session.flush()
    for _ in range(_SEQ_TRIES):
        seq = db.session.scalar(
            sa.select(sa.func.coalesce(sa.func.max(VaSubmissions.interview_seq), 0) + 1)
            .where(VaSubmissions.case_number == case_number)
        )
        try:
            with db.session.begin_nested():
                submission.case_number, submission.interview_seq = case_number, seq
                db.session.flush()
            return
        except IntegrityError:
            continue
    raise RuntimeError("Could not number the interview.")


def parse_phone_counter(value) -> int | None:
    """The phone's ``phone_case_seq`` for a new case, or None when absent or unusable."""
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= PHONE_COUNTER_MAX:
        return None
    return value


def attach_phone_alias(death: VaDeathRegister, device_id, counter) -> None:
    """Label a case a phone created with ``<device code>-<counter>``. The code
    is the authenticated device's own; the phone sends only the counter. A
    case already labelled keeps its alias (a resend). A taken alias never
    blocks the upload: the case is kept without one."""
    counter = parse_phone_counter(counter)
    if counter is None or device_id is None or death.phone_alias is not None:
        return
    code = db.session.scalar(sa.select(AuthDevice.device_code).where(AuthDevice.device_id == device_id))
    if code is None:
        return
    alias = f"{code}-{counter:03d}"
    db.session.flush()
    try:
        with db.session.begin_nested():
            death.phone_alias = alias
            db.session.add(MapCaseNumberAlias(alias=alias, kind="phone", death_id=death.death_id))
            db.session.flush()
    except IntegrityError:
        death.phone_alias = None
        log.warning("phone alias taken, case kept without it | death_id=%s | device_id=%s",
                    death.death_id, device_id)


def interview_seqs(va_sids) -> dict[str, int | None]:
    """``{va_sid: interview_seq}`` for a page of cases, one primary-key query."""
    va_sids = {sid for sid in va_sids if sid}
    if not va_sids:
        return {}
    return dict(db.session.execute(
        sa.select(VaSubmissions.va_sid, VaSubmissions.interview_seq).where(VaSubmissions.va_sid.in_(va_sids))
    ).all())


def old_ids_by_death(deaths) -> dict:
    """``{death_id: [old id, ...]}`` for a page of cases, one query: the
    non-phone aliases (old ids, earlier-project numbers) keyed by the case or
    by its submission. Every death has a key; a phone searches on these."""
    deaths = list(deaths)
    found = {d.death_id: [] for d in deaths}
    if not deaths:
        return found
    by_sid = {d.va_sid: d.death_id for d in deaths if d.va_sid}
    rows = db.session.execute(
        sa.select(MapCaseNumberAlias.alias, MapCaseNumberAlias.death_id, MapCaseNumberAlias.va_sid)
        .where(MapCaseNumberAlias.kind != "phone")
        .where(sa.or_(MapCaseNumberAlias.death_id.in_(list(found)), MapCaseNumberAlias.va_sid.in_(list(by_sid))))
        .order_by(MapCaseNumberAlias.alias)
    ).all()
    for alias, death_id, va_sid in rows:
        key = death_id if death_id in found else by_sid.get(va_sid)
        if key is not None and alias not in found[key]:
            found[key].append(alias)
    return found


def draft_case_fields(drafts) -> dict:
    """``{draft_id: {case_number, interview_seq, phone_alias}}`` for drafts,
    one query: the case's number and alias, and the place of the draft's own
    interview (null until submitted)."""
    drafts = list(drafts)
    if not drafts:
        return {}
    cases = {
        death_id: (number, alias) for death_id, number, alias in db.session.execute(
            sa.select(VaDeathRegister.death_id, VaDeathRegister.unique_id, VaDeathRegister.phone_alias)
            .where(VaDeathRegister.death_id.in_({d.death_id for d in drafts if d.death_id}))
        )
    } if any(d.death_id for d in drafts) else {}
    seqs = interview_seqs(d.va_sid for d in drafts)
    fields = {}
    for d in drafts:
        number, alias = cases.get(d.death_id, (None, None))
        fields[d.draft_id] = {"case_number": number, "interview_seq": seqs.get(d.va_sid), "phone_alias": alias}
    return fields


def device_code_for(device_id) -> str | None:
    if device_id is None:
        return None
    return db.session.scalar(sa.select(AuthDevice.device_code).where(AuthDevice.device_id == device_id))


# ---------------------------------------------------------------------------
# Backfill (flask case-numbers backfill)
# ---------------------------------------------------------------------------


def _project_ids() -> list[str]:
    return list(db.session.scalars(sa.text("SELECT project_id FROM va_project_master ORDER BY project_id")))


#: ``format_case_number`` in SQL, over a ``va_death_register`` row ``r``.
_NEW_NUMBER = ("r.project_id || '-' || CASE WHEN r.death_number < 1000000 "
               "THEN lpad(r.death_number::text, 6, '0') ELSE r.death_number::text END")
_REGISTER_TO_RENUMBER = f"FROM va_death_register r WHERE r.unique_id <> {_NEW_NUMBER}"

#: Each submission's case: a submitted draft on the case, or the case's own va_sid.
_SUBMISSION_CASE = """
    SELECT DISTINCT ON (s.va_sid) s.va_sid, r.unique_id, s.va_submission_date
    FROM va_submissions s
    JOIN (
        SELECT d.va_sid, d.death_id FROM va_web_intake_drafts d
        WHERE d.va_sid IS NOT NULL AND d.death_id IS NOT NULL
        UNION ALL
        SELECT r.va_sid, r.death_id FROM va_death_register r WHERE r.va_sid IS NOT NULL
    ) link ON link.va_sid = s.va_sid
    JOIN va_death_register r ON r.death_id = link.death_id
    WHERE s.case_number IS NULL
    ORDER BY s.va_sid
"""

#: Training copies without their ``<session code>-<nnn>`` alias. The text is
#: the copy's own ``unique_id`` (va_uniqueid_real), built from the same two
#: values in ``training_demo_service._new_payload``.
_TRAINING_ALIAS = """
    FROM map_training_cases t
    JOIN mas_training_sessions ts ON ts.training_session_id = t.training_session_id
    -- f"{code}-{n:03d}": at least 3 digits, never cut (copy 1000 is S001-1000).
    CROSS JOIN LATERAL (SELECT ts.session_code || '-'
        || lpad(t.case_number::text, greatest(3, length(t.case_number::text)), '0') AS alias) a
    WHERE NOT EXISTS (SELECT 1 FROM map_case_number_aliases m WHERE m.alias = a.alias AND m.va_sid = t.va_sid)
"""

_UNLINKED = """
    FROM va_submissions s JOIN va_forms f ON f.form_id = s.va_form_id
    -- A training copy's session and place (at most one row: va_sid is the key).
    LEFT JOIN map_training_cases tc ON tc.va_sid = s.va_sid
    LEFT JOIN mas_training_sessions tcs ON tcs.training_session_id = tc.training_session_id
    WHERE s.case_number IS NULL
      AND NOT EXISTS (SELECT 1 FROM va_web_intake_drafts d WHERE d.va_sid = s.va_sid AND d.death_id IS NOT NULL)
      AND NOT EXISTS (SELECT 1 FROM va_death_register r WHERE r.va_sid = s.va_sid)
"""


def backfill(*, apply: bool = False, batch_size: int = BACKFILL_BATCH, actor: str | None = None) -> dict:
    """Bring existing rows to the case-number scheme; returns counts only.

    A dry run (the default) writes nothing and draws no number. Every step
    skips rows already done, so a rerun after an interruption continues.
    Order: register ids (old value kept as an alias; submissions already
    carrying the old id follow), open drafts, sequences above each project's
    highest number, submissions of a case (``/1``, ``/2`` by submission
    time), submissions without a case (numbers from their project's
    sequence; training copies in session and copy order, the rest by
    submission date), training copies' ``<session>-<nnn>``
    aliases, device codes. Submitted payloads, ODK
    content and ``va_uniqueid_masked`` are never touched. The training
    project is numbered like any other (owner, 2026-12-16).

    An applied run first commits one ``auth_security_events`` row
    (``case_numbers_backfill``) with *actor* and the counts, so even an
    interrupted run is on record.
    """
    sql = sa.text
    counts = {
        "register_renumbered": db.session.scalar(sql(f"SELECT count(*) {_REGISTER_TO_RENUMBER}")),
        "drafts_renumbered": db.session.scalar(sql(
            "SELECT count(*) FROM va_web_intake_drafts d JOIN va_death_register r ON r.death_id = d.death_id "
            f"WHERE d.status = 'draft' AND d.unique_id <> {_NEW_NUMBER}")),
        "case_submissions_numbered": db.session.scalar(sql(f"SELECT count(*) FROM ({_SUBMISSION_CASE}) x")),
        "unlinked_submissions_numbered": db.session.scalar(
            sql(f"SELECT count(*) {_UNLINKED}")),
        "training_aliases_added": db.session.scalar(sql(f"SELECT count(*) {_TRAINING_ALIAS}")),
        "devices_coded": db.session.scalar(sql("SELECT count(*) FROM auth_devices WHERE device_code IS NULL")),
    }
    if not apply:
        return counts
    record_security_event(
        user_id=None, event_type="case_numbers_backfill",
        detail={"actor": actor or "-", "batch_size": batch_size, "counts": counts},
    )
    db.session.commit()
    _renumber_register(batch_size)
    # Open drafts are few (one per interviewer per case in progress).
    db.session.execute(sql(
        "UPDATE va_web_intake_drafts d SET unique_id = r.unique_id FROM va_death_register r "
        "WHERE r.death_id = d.death_id AND d.status = 'draft' AND d.unique_id <> r.unique_id"))
    for project_id in _project_ids():
        raise_sequence_above_max(project_id)
    db.session.commit()
    _number_case_submissions(batch_size)
    _number_unlinked_submissions(batch_size)
    # Training copies are a few hundred per session: one statement.
    db.session.execute(sql(
        "INSERT INTO map_case_number_aliases (alias, kind, va_sid, created_at) "
        f"SELECT a.alias, 'old_unique_id', t.va_sid, now() {_TRAINING_ALIAS} "
        "ON CONFLICT (alias, va_sid) DO NOTHING"))
    db.session.commit()
    _code_devices(batch_size)
    for project_id in _project_ids():
        raise_sequence_above_max(project_id)
    db.session.commit()
    return counts


def _renumber_register(batch_size: int) -> None:
    while True:
        rows = db.session.execute(sa.text(
            f"SELECT r.death_id, r.project_id, r.death_number, r.unique_id {_REGISTER_TO_RENUMBER} "
            "ORDER BY r.death_id LIMIT :n"), {"n": batch_size}).all()
        if not rows:
            return
        for death_id, project_id, number, old in rows:
            new = format_case_number(project_id, number)
            db.session.execute(sa.text(
                "INSERT INTO map_case_number_aliases (alias, kind, death_id, created_at) "
                "VALUES (:a, 'old_unique_id', :d, now()) ON CONFLICT (alias, death_id) DO NOTHING"), {"a": old, "d": death_id})
            db.session.execute(sa.text("UPDATE va_death_register SET unique_id = :new WHERE death_id = :d"),
                               {"new": new, "d": death_id})
            # A submission numbered under the old id (after the deploy, before this run) follows.
            db.session.execute(sa.text("UPDATE va_submissions SET case_number = :new WHERE case_number = :old"),
                               {"new": new, "old": old})
        db.session.commit()


def _number_case_submissions(batch_size: int) -> None:
    while True:
        cases = list(db.session.scalars(sa.text(
            f"SELECT DISTINCT unique_id FROM ({_SUBMISSION_CASE}) x ORDER BY unique_id LIMIT :n"),
            {"n": batch_size}))
        if not cases:
            return
        rows = db.session.execute(sa.text(
            f"SELECT va_sid, unique_id FROM ({_SUBMISSION_CASE}) x WHERE unique_id = ANY(:c) "
            "ORDER BY unique_id, va_submission_date NULLS LAST, va_sid"), {"c": cases}).all()
        top = dict(db.session.execute(sa.text(
            "SELECT case_number, max(interview_seq) FROM va_submissions WHERE case_number = ANY(:c) "
            "GROUP BY case_number"), {"c": cases}).all())
        for va_sid, case_number in rows:
            top[case_number] = (top.get(case_number) or 0) + 1
            db.session.execute(sa.text(
                "UPDATE va_submissions SET case_number = :c, interview_seq = :s WHERE va_sid = :v"),
                {"c": case_number, "s": top[case_number], "v": va_sid})
        db.session.commit()


def _number_unlinked_submissions(batch_size: int) -> None:
    for project_id in _project_ids():
        while True:
            sids = list(db.session.scalars(sa.text(
                f"SELECT s.va_sid {_UNLINKED} AND f.project_id = :p "
                # Training copies in session order (S001 copy 1, 2, 3, ... then
                # S002; S1000 after S999), the rest by submission date.
                "ORDER BY length(tcs.session_code) NULLS LAST, tcs.session_code, tc.case_number,"
                " s.va_submission_date NULLS LAST, s.va_sid LIMIT :n"),
                {"p": project_id, "n": batch_size}))
            if not sids:
                break
            for va_sid in sids:
                _, case_number = allocate(project_id)
                db.session.execute(sa.text(
                    "UPDATE va_submissions SET case_number = :c, interview_seq = 1 WHERE va_sid = :v"),
                    {"c": case_number, "v": va_sid})
            db.session.commit()


def _code_devices(batch_size: int) -> None:
    while True:
        ids = list(db.session.scalars(sa.text(
            "SELECT device_id FROM auth_devices WHERE device_code IS NULL ORDER BY device_id LIMIT :n"),
            {"n": batch_size}))
        if not ids:
            return
        connection = db.session.connection()
        for device_id in ids:
            connection.execute(sa.text("UPDATE auth_devices SET device_code = :c WHERE device_id = :d"),
                               {"c": new_device_code(connection), "d": device_id})
        db.session.commit()

