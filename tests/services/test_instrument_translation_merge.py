"""``merge-rows`` / ``export-rows``: human beats machine, re-runnable, never invents."""

import json

from click.testing import CliRunner

from app import db
from app.commands.instrument_translations import instrument_translations_group
from app.models.mas_instrument_locales import (
    SOURCE_EDITED,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
    MapInstrumentTranslations,
    MasInstrumentLocales,
)
from app.services import instrument_translation_merge as merge
from app.services.instrument_translation_service import InstrumentTranslationError
from tests.services import test_instrument_translation_xliff as xliff

_Fixture = xliff.InstrumentTranslationXliffTests
I = xliff.INSTRUMENT


def _row(key, text, locale="hi", source=SOURCE_IMPORTED, kind="question", field="label",
         taken_from="staging"):
    return dict(locale=locale, item_kind=kind, item_key=key, field=field, text=text, source=source,
                taken_from=taken_from)


class MergeRowsTests(_Fixture):
    def setUp(self):
        super().setUp()
        db.session.add(MasInstrumentLocales(instrument_code=I, locale_code="ta", language_name="Tamil"))
        # hi holds: Q1 label/hint, Q2 label, yes label (imported). Make the hint and the
        # group label machine drafts.
        self._set("question", "Q1", "hint", "पुराना संकेत", SOURCE_MACHINE)
        self._set("question", "consent", "label", "मशीन सहमति", SOURCE_MACHINE)
        db.session.flush()

    def _set(self, kind, key, field, text, source, locale="hi"):
        row = db.session.get(MapInstrumentTranslations, (I, locale, kind, key, field))
        if row is None:
            row = MapInstrumentTranslations(
                instrument_code=I, locale_code=locale, item_kind=kind, item_key=key, field=field
            )
            db.session.add(row)
        row.text, row.source = text, source

    def _stored(self, kind, key, field="label", locale="hi"):
        return db.session.get(MapInstrumentTranslations, (I, locale, kind, key, field))

    def _version(self, locale):
        db.session.expire_all()
        return db.session.get(MasInstrumentLocales, (I, locale)).version

    def _all_outcomes(self):
        return [
            _row("Q1", "पहला प्रश्न"),                                      # already
            _row("choice-none", "x", kind="choice"),                         # unknown item
            _row("yes_no/no", "  ", kind="choice"),                          # empty
            _row("Q2", "Second question"),                                   # english copy
            _row("Q1", "வணக்கம் உலகம்", field="hint"),                       # mixed script
            _row("Q1", "${nope} प्रश्न", field="hint"),                      # invalid
            _row("yes_no/no", "नहीं", kind="choice"),                        # added
            _row("Q1", "नया संकेत", field="hint"),                          # replaced_machine
            _row("consent", "दूसरी मशीन", source=SOURCE_MACHINE),            # kept_machine
            _row("Q2", "कोई और दूसरा", source=SOURCE_EDITED),                # kept_human_conflict
            _row("Q2", "मशीन दूसरा", source=SOURCE_MACHINE),                  # kept_human
            _row("Q1", "x", locale="xx"),                                    # no locale
        ]

    def test_every_outcome_is_counted_and_nothing_is_written_in_a_dry_run(self):
        before = self._version("hi")
        result = merge.merge_rows(I, self._all_outcomes(), apply=False, accept_human=True)
        hi = result["locales"]["hi"]
        for outcome in ("already", "skipped_unknown_item", "skipped_empty", "skipped_english_copy",
                        "skipped_mixed_script", "skipped_invalid", "added", "replaced_machine",
                        "kept_machine", "kept_human", "kept_human_conflict"):
            self.assertEqual(hi[outcome], 1, outcome)
        self.assertEqual(result["locales"]["xx"]["skipped_no_locale"], 1)
        self.assertEqual(result["conflicts"], [
            {"locale": "hi", "item_key": "Q2", "field": "label", "stored_source": SOURCE_IMPORTED}])
        self.assertIsNone(self._stored("choice", "yes_no/no"))
        self.assertEqual(self._stored("question", "Q1", "hint").text, "पुराना संकेत")
        self.assertEqual(self._version("hi"), before)

    def test_apply_human_beats_machine_is_idempotent_and_bumps_once(self):
        before_hi, before_ta = self._version("hi"), self._version("ta")
        rows = self._all_outcomes() + [_row("Q2", "இரண்டாவது", locale="ta")]
        merge.merge_rows(I, rows, apply=True, accept_human=True)
        no = self._stored("choice", "yes_no/no")
        self.assertEqual((no.text, no.source, no.updated_by), ("नहीं", SOURCE_IMPORTED, None))
        hint = self._stored("question", "Q1", "hint")
        self.assertEqual((hint.text, hint.source), ("नया संकेत", SOURCE_IMPORTED))
        self.assertEqual(self._stored("question", "consent").text, "मशीन सहमति")  # machine kept
        self.assertEqual(self._stored("question", "Q2").text, "दूसरा प्रश्न")  # human kept
        self.assertEqual(self._version("hi"), before_hi + 1)  # two rows touched, one bump
        self.assertEqual(self._version("ta"), before_ta + 1)

        again = merge.merge_rows(I, rows, apply=True, accept_human=True)
        self.assertEqual(self._version("hi"), before_hi + 1)
        self.assertEqual(again["touched"], [])
        self.assertEqual(again["locales"]["hi"]["already"], 3)
        self.assertEqual(again["locales"]["hi"]["added"], 0)

    def test_human_row_marks_an_identical_machine_draft_as_human(self):
        self.assertEqual(self._stored("question", "Q1", "hint").source, SOURCE_MACHINE)
        rows = [_row("Q1", "पुराना संकेत", field="hint", source=SOURCE_EDITED)]
        result = merge.merge_rows(I, rows, apply=True, accept_human=True)
        self.assertEqual(result["locales"]["hi"]["replaced_machine"], 1)
        hint = self._stored("question", "Q1", "hint")
        self.assertEqual((hint.text, hint.source), ("पुराना संकेत", SOURCE_EDITED))
        again = merge.merge_rows(I, rows, apply=True, accept_human=True)
        self.assertEqual(again["locales"]["hi"]["already"], 1)

    def test_machine_never_replaces_human_or_a_machine_draft(self):
        result = merge.merge_rows(I, [
            _row("Q1", "मशीन पाठ", source=SOURCE_MACHINE),
            _row("consent", "दूसरी मशीन", source=SOURCE_MACHINE),
        ], apply=True)
        self.assertEqual(result["locales"]["hi"]["kept_human"], 1)
        self.assertEqual(result["locales"]["hi"]["kept_human_conflict"], 0)
        self.assertEqual(result["conflict_total"], 0)
        self.assertEqual(result["conflicts"], [])
        self.assertEqual(result["locales"]["hi"]["kept_machine"], 1)
        self.assertEqual(self._stored("question", "Q1").text, "पहला प्रश्न")
        self.assertEqual(result["touched"], [])

    def test_the_conflict_list_is_capped(self):
        rows = [_row("Q2", f"भिन्न {n}") for n in range(30)]
        result = merge.merge_rows(I, rows, apply=False, accept_human=True)
        self.assertEqual(result["conflict_total"], 30)
        self.assertEqual(len(result["conflicts"]), merge.CONFLICT_LIMIT)

    def test_human_against_a_different_stored_human_is_the_conflict(self):
        result = merge.merge_rows(I, [_row("Q1", "कोई और पहला", source=SOURCE_EDITED)], apply=True)
        self.assertEqual(result["locales"]["hi"]["kept_human_conflict"], 1)
        self.assertEqual(result["locales"]["hi"]["kept_human"], 0)
        self.assertEqual(result["conflict_total"], 1)
        self.assertEqual(self._stored("question", "Q1").text, "पहला प्रश्न")

    def test_export_writes_taken_from_and_a_human_export_merges_with_accept_human(self):
        runner = CliRunner()
        out = self.tmp / "h.json"
        done = runner.invoke(instrument_translations_group, [
            "export-rows", I, str(out), "--source", "human", "--taken-from", " dev box "])
        self.assertEqual(done.exit_code, 0, done.output)
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["taken_from"], "dev box")
        default = self.tmp / "d.json"
        runner.invoke(instrument_translations_group, ["export-rows", I, str(default)])
        self.assertEqual(json.loads(default.read_text(encoding="utf-8"))["taken_from"], "dev")
        for bad in ("", "x" * 41, "a/b", "é"):
            refused = runner.invoke(instrument_translations_group, [
                "export-rows", I, str(self.tmp / "bad.json"), "--taken-from", bad])
            self.assertNotEqual(refused.exit_code, 0, bad)
        # Delete a human row, then merge the export back: it applies only with --accept-human.
        db.session.delete(self._stored("question", "Q2"))
        db.session.flush()
        blocked = runner.invoke(instrument_translations_group, ["merge-rows", I, str(out)])
        self.assertIn("skipped_human_unconfirmed=1", blocked.output)
        who = self.base_admin_user.email
        applied = runner.invoke(instrument_translations_group, [
            "merge-rows", I, str(out), "--accept-human", "--apply", "--actor", who])
        self.assertIn("added=1", applied.output)
        self.assertEqual(self._stored("question", "Q2").text, "दूसरा प्रश्न")
        # An old file without taken_from stays unconfirmed even with the flag.
        document = json.loads(out.read_text(encoding="utf-8"))
        del document["taken_from"]
        old = self.tmp / "old.json"
        old.write_text(json.dumps(document), encoding="utf-8")
        db.session.delete(self._stored("question", "Q2"))
        db.session.flush()
        old_run = runner.invoke(instrument_translations_group, [
            "merge-rows", I, str(old), "--accept-human", "--apply", "--actor", who])
        self.assertIn("skipped_human_unconfirmed=1", old_run.output)
        self.assertIsNone(self._stored("question", "Q2"))

    def test_read_snapshot_takes_header_or_row_locale_and_source(self):
        path = self.tmp / "s.json"
        path.write_text(json.dumps({
            "locale": "hi", "source": "machine",
            "rows": [
                {"item_kind": "question", "item_key": "Q1", "field": "label", "text": "a"},
                {"locale": "ta", "source": "edited", "item_kind": "question",
                 "item_key": "Q1", "field": "label", "text": "b"},
            ]}), encoding="utf-8")
        first, second = merge.read_snapshot(path)
        self.assertEqual((first["locale"], first["source"]), ("hi", "machine"))
        self.assertEqual((second["locale"], second["source"]), ("ta", "edited"))

    def test_read_snapshot_refuses_no_rows_and_bad_values(self):
        for name, body in (
            ("empty", {"rows": []}),
            ("kind", {"locale": "hi", "rows": [dict(item_kind="x", item_key="Q", field="label", text="t")]}),
            ("field", {"locale": "hi", "rows": [dict(item_kind="question", item_key="Q", field="x", text="t")]}),
            ("source", {"locale": "hi", "rows": [dict(item_kind="question", item_key="Q", field="label",
                                                      text="t", source="robot")]}),
        ):
            path = self.tmp / f"{name}.json"
            path.write_text(json.dumps(body), encoding="utf-8")
            with self.subTest(name), self.assertRaises(InstrumentTranslationError):
                merge.read_snapshot(path)

    def test_export_then_merge_is_all_already(self):
        out = self.tmp / "out.json"
        runner = CliRunner()
        done = runner.invoke(instrument_translations_group, ["export-rows", I, str(out)])
        self.assertEqual(done.exit_code, 0, done.output)
        document = json.loads(out.read_text(encoding="utf-8"))
        keys = [(r["locale"], r["item_kind"], r["item_key"], r["field"]) for r in document["rows"]]
        self.assertGreaterEqual(len(keys), 5)
        self.assertEqual(keys, sorted(keys))
        merged = runner.invoke(instrument_translations_group, [
            "merge-rows", I, str(out), "--apply", "--actor", self.base_admin_user.email])
        self.assertEqual(merged.exit_code, 0, merged.output)
        self.assertIn(f"already={len(keys)}", merged.output)
        self.assertNotIn("added", merged.output)
        human = self.tmp / "human.json"
        runner.invoke(instrument_translations_group, ["export-rows", I, str(human), "--source", "human"])
        sources = {r["source"] for r in json.loads(human.read_text(encoding="utf-8"))["rows"]}
        self.assertEqual(sources, {SOURCE_IMPORTED})

    def test_cli_dry_run_by_default_then_apply_commits(self):
        path = self.tmp / "m.json"
        path.write_text(json.dumps({"locale": "hi", "taken_from": "staging", "rows": [
            dict(item_kind="choice", item_key="yes_no/no", field="label", text="नहीं", source="edited")]}),
            encoding="utf-8")
        runner = CliRunner()
        dry = runner.invoke(instrument_translations_group, ["merge-rows", I, str(path), "--accept-human"])
        self.assertEqual(dry.exit_code, 0, dry.output)
        self.assertIn("Dry run", dry.output)
        self.assertIn("added=1", dry.output)
        self.assertIsNone(self._stored("choice", "yes_no/no"))
        done = runner.invoke(instrument_translations_group, [
            "merge-rows", I, str(path), "--apply", "--accept-human", "--actor", self.base_admin_user.email])
        self.assertEqual(done.exit_code, 0, done.output)
        self.assertEqual(self._stored("choice", "yes_no/no").source, SOURCE_EDITED)
        self.assertEqual(self._stored("choice", "yes_no/no").updated_by, self.base_admin_user.user_id)

    def test_apply_needs_an_actor(self):
        path = self.tmp / "m.json"
        path.write_text(json.dumps({"locale": "hi", "source": "machine", "rows": [
            dict(item_kind="choice", item_key="yes_no/no", field="label", text="नहीं")]}),
            encoding="utf-8")
        done = CliRunner().invoke(instrument_translations_group, ["merge-rows", I, str(path), "--apply"])
        self.assertNotEqual(done.exit_code, 0)
        self.assertIn("--actor is required with --apply", done.output)
        self.assertIsNone(self._stored("choice", "yes_no/no"))

    def test_human_row_needs_taken_from_and_the_flag(self):
        blocked = [
            _row("yes_no/no", "नहीं", kind="choice", taken_from=""),   # added, no origin
            _row("Q1", "नया संकेत", field="hint", taken_from=""),      # replaced_machine, no origin
        ]
        before = self._version("hi")
        for rows, accept in ((blocked, True), ([dict(r, taken_from="staging") for r in blocked], False)):
            result = merge.merge_rows(I, rows, apply=True, accept_human=accept)
            self.assertEqual(result["locales"]["hi"]["skipped_human_unconfirmed"], 2)
            self.assertEqual(result["locales"]["hi"]["added"], 0)
            self.assertEqual(result["touched"], [])
            self.assertIsNone(self._stored("choice", "yes_no/no"))
            self.assertEqual(self._stored("question", "Q1", "hint").source, SOURCE_MACHINE)
            self.assertEqual(self._version("hi"), before)

    def test_human_row_applied_with_both_and_machine_rows_unaffected(self):
        human = _row("Q1", "नया संकेत", field="hint")  # replaces the machine draft
        self.assertEqual(
            merge.merge_rows(I, [human], apply=False, accept_human=True)["locales"]["hi"]["replaced_machine"], 1)
        machine = _row("yes_no/no", "नहीं", kind="choice", source=SOURCE_MACHINE, taken_from="")
        counts = merge.merge_rows(I, [human, machine], apply=True, accept_human=False)["locales"]["hi"]
        self.assertEqual((counts["skipped_human_unconfirmed"], counts["added"]), (1, 1))
        self.assertEqual(self._stored("choice", "yes_no/no").source, SOURCE_MACHINE)  # machine row written
        self.assertEqual(self._stored("question", "Q1", "hint").source, SOURCE_MACHINE)  # human blocked
        merge.merge_rows(I, [human], apply=True, accept_human=True)
        self.assertEqual(self._stored("question", "Q1", "hint").text, "नया संकेत")

    def test_dry_run_reason_in_cli_and_snapshot_taken_from(self):
        path = self.tmp / "h.json"
        path.write_text(json.dumps({"locale": "hi", "taken_from": " staging ", "rows": [
            dict(item_kind="choice", item_key="yes_no/no", field="label", text="नहीं", source="edited")]}),
            encoding="utf-8")
        self.assertEqual(merge.read_snapshot(path)[0]["taken_from"], "staging")
        bad = self.tmp / "b.json"
        bad.write_text(json.dumps({"locale": "hi", "taken_from": 7, "rows": [
            dict(item_kind="choice", item_key="yes_no/no", field="label", text="नहीं", source="edited")]}),
            encoding="utf-8")
        self.assertEqual(merge.read_snapshot(bad)[0]["taken_from"], "")
        out = CliRunner().invoke(instrument_translations_group, ["merge-rows", I, str(path)])
        self.assertIn("skipped_human_unconfirmed=1", out.output)
        self.assertIn("needs taken_from in the file and --accept-human", out.output)

    def test_actor_is_recorded_on_added_and_replaced_rows_and_logged_without_text(self):
        actor = self.base_admin_user.user_id
        rows = [_row("yes_no/no", "नहीं", kind="choice"), _row("Q1", "नया संकेत", field="hint")]
        with self.assertLogs(merge.log, level="INFO") as logs:
            merge.merge_rows(I, rows, apply=True, accept_human=True, actor_id=actor, files=["a.json"])
        self.assertEqual(self._stored("choice", "yes_no/no").updated_by, actor)
        self.assertEqual(self._stored("question", "Q1", "hint").updated_by, actor)
        line = logs.output[0]
        for part in ("locale=hi", "added=1", "replaced_machine=1", "files=a.json", f"actor={actor}", "mode=apply"):
            self.assertIn(part, line)
        self.assertNotIn("नहीं", line)


for _name in dir(_Fixture):
    if _name.startswith("test") and _name not in MergeRowsTests.__dict__:
        setattr(MergeRowsTests, _name, None)
