"""``flask instrument-translations apply-corrections``: guarded and re-runnable (digitva-0l6o)."""

import json
import uuid

from click.testing import CliRunner

from app import db
from app.commands.instrument_translations import classify_correction, instrument_translations_group
from app.models import VaStatuses, VaUsers
from app.models.mas_instrument_locales import SOURCE_EDITED, MapInstrumentTranslations
from tests.services import test_instrument_translation_xliff as xliff

# Reuse the xliff fixture's synthetic form and Hindi rows, but not its tests.
_Fixture = xliff.InstrumentTranslationXliffTests


def test_classify_correction():
    assert classify_correction("old", "old", "new") == "apply"
    assert classify_correction(" new ", "old", "new") == "already"
    assert classify_correction("edited by someone", "old", "new") == "changed"
    assert classify_correction(None, None, "new") == "apply"  # a missing row is added
    assert classify_correction(None, "old", "new") == "changed"


class ApplyCorrectionsTests(_Fixture):
    def _text(self, kind, key):
        row = db.session.get(MapInstrumentTranslations, (xliff.INSTRUMENT, "hi", kind, key, "label"))
        return row.text if row else None

    def _actor(self):
        """The administrator the run is attributed to (--actor must be an active admin)."""
        return self.base_admin_user

    def _run(self, path, *flags):
        if "--apply" in flags and "--actor" not in flags:
            flags = (*flags, "--actor", self._actor().email)
        return CliRunner().invoke(
            instrument_translations_group, ["apply-corrections", xliff.INSTRUMENT, str(path), *flags]
        )

    def test_apply_requires_actor_and_records_it(self):
        path = self.tmp / "c.json"
        path.write_text(json.dumps([dict(locale="hi", item_kind="question", item_key="Q1",
                                         db_now="पहला प्रश्न", proposed="नया")]), encoding="utf-8")
        refused = CliRunner().invoke(
            instrument_translations_group, ["apply-corrections", xliff.INSTRUMENT, str(path), "--apply"]
        )
        self.assertNotEqual(refused.exit_code, 0)
        self.assertIn("--actor is required", refused.output)
        self.assertEqual(self._text("question", "Q1"), "पहला प्रश्न")
        actor = self._actor()
        done = self._run(path, "--apply", "--actor", actor.email)
        self.assertEqual(done.exit_code, 0, done.output)
        row = db.session.get(MapInstrumentTranslations, (xliff.INSTRUMENT, "hi", "question", "Q1", "label"))
        self.assertEqual(row.updated_by, actor.user_id)

    def test_actor_must_be_an_active_administrator(self):
        path = self.tmp / "c.json"
        path.write_text(json.dumps([dict(locale="hi", item_kind="question", item_key="Q1",
                                         db_now="पहला प्रश्न", proposed="नया")]), encoding="utf-8")
        plain = VaUsers(
            name="Plain User", email=f"plain_{uuid.uuid4().hex[:8]}@example.com",
            vacode_language=["English"], permission={}, landing_page="admin",
            pw_reset_t_and_c=True, email_verified=True, user_status=VaStatuses.active,
        )
        plain.set_password("password")
        db.session.add(plain)
        db.session.flush()
        refused = CliRunner().invoke(instrument_translations_group, [
            "apply-corrections", xliff.INSTRUMENT, str(path), "--apply", "--actor", plain.email])
        self.assertNotEqual(refused.exit_code, 0)
        self.assertIn("--actor must name an active administrator", refused.output)
        unknown = CliRunner().invoke(instrument_translations_group, [
            "apply-corrections", xliff.INSTRUMENT, str(path), "--apply", "--actor", "nobody@example.com"])
        self.assertIn("No DigitVA user found for --actor", unknown.output)
        self.assertEqual(self._text("question", "Q1"), "पहला प्रश्न")

    def test_a_failed_row_does_not_discard_the_good_rows_around_it(self):
        rows = [
            dict(locale="hi", item_kind="question", item_key="Q1", db_now="पहला प्रश्न", proposed="एक"),
            dict(locale="hi", item_kind="question", item_key="NOPE", db_now=None, proposed="x"),
            dict(locale="hi", item_kind="choice", item_key="yes_no/no", db_now=None, proposed="नहीं"),
        ]
        path = self.tmp / "c.json"
        path.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        done = self._run(path, "--apply")
        self.assertEqual(done.exit_code, 0, done.output)
        self.assertIn("FAILED  hi/NOPE", done.output)
        self.assertIn("Applied 2, already 0, skipped (changed since) 0, failed 1.", done.output)
        self.assertEqual(self._text("question", "Q1"), "एक")
        self.assertEqual(self._text("choice", "yes_no/no"), "नहीं")
        self.assertIsNone(self._text("question", "NOPE"))

    def test_dry_run_writes_nothing_then_apply_is_guarded_and_rerunnable(self):
        rows = [
            dict(locale="hi", item_kind="question", item_key="Q1", db_now="पहला प्रश्न", proposed="नया प्रश्न"),
            dict(locale="hi", item_kind="question", item_key="Q2", db_now="someone else's text", proposed="x"),
            dict(locale="hi", item_kind="choice", item_key="yes_no/no", db_now=None, proposed="नहीं"),
        ]
        path = self.tmp / "corrections.json"
        path.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(self._text("question", "Q1"), "पहला प्रश्न")  # subject present before change

        dry = self._run(path)
        self.assertEqual(dry.exit_code, 0, dry.output)
        self.assertIn("Dry run: would apply 2, already 0, skipped (changed since) 1", dry.output)
        self.assertEqual(self._text("question", "Q1"), "पहला प्रश्न")
        self.assertIsNone(self._text("choice", "yes_no/no"))

        done = self._run(path, "--apply")
        self.assertEqual(done.exit_code, 0, done.output)
        self.assertEqual(self._text("question", "Q1"), "नया प्रश्न")
        self.assertEqual(self._text("choice", "yes_no/no"), "नहीं")
        self.assertEqual(self._text("question", "Q2"), "दूसरा प्रश्न")  # the guarded row is untouched
        q1 = db.session.get(MapInstrumentTranslations, (xliff.INSTRUMENT, "hi", "question", "Q1", "label"))
        self.assertEqual(q1.source, SOURCE_EDITED)

        again = self._run(path, "--apply")
        self.assertIn("Applied 0, already 2, skipped (changed since) 1", again.output)


for _name in dir(_Fixture):
    if _name.startswith("test") and _name not in ApplyCorrectionsTests.__dict__:
        setattr(ApplyCorrectionsTests, _name, None)  # do not re-run the xliff tests here
