"""Case-number lookup and display (docs/policy/case-numbers.md, digitva-awv5d).

One case AZTA01-000697 in the authz fixture's unit P1 has two interviews
(``cn-a`` first, ``cn-b`` second), the phone alias K4821-003 and the old id
DH01-000697. ``cn-x`` is AZTB01-000697 in project AZTB01, which ``coder_p1``
and ``dm_ta`` cannot reach. ``cn-n`` has no case number yet (before the
backfill).
"""
import csv
import io
import unittest
import uuid
from datetime import date, datetime

import sqlalchemy as sa

from app import db
from app.models import VaDeathRegister, VaSubmissions, VaSubmissionWorkflow
from app.models.map_case_number_aliases import MapCaseNumberAlias
from app.services import case_number_lookup as lookup
from app.services import org_unit_routing_service as routing
from app.services.data_management_service import (
    CSV_EXPORT_CASE_NUMBER_HEADERS,
    dm_submissions_export_csv,
    dm_submissions_page,
)
from app.services.sitepi_reporting_service import get_sitepi_dashboard_data
from app.services.workflow.definition import WORKFLOW_READY_FOR_CODING, WORKFLOW_REVIEWER_ELIGIBLE
from tests.authz.fixture import FORMS, TA, AuthzFixtureMixin
from tests.base import BaseTestCase

SIDS = ("cn-a", "cn-b", "cn-x", "cn-n", "cn-r")


class ParseAndLabelTests(unittest.TestCase):
    def test_every_input_form(self):
        expect = {
            "POD001-000697": ("POD001", 697, None),
            "pod001 697": ("POD001", 697, None),
            "  Pod001 -  000697 ": ("POD001", 697, None),
            "POD001-697": ("POD001", 697, None),
            "000697": (None, 697, None),
            "697": (None, 697, None),
            "POD001-000697/2": ("POD001", 697, 2),
            "pod001-000697 / 1": ("POD001", 697, 1),
            "K4821-003": ("K4821", 3, None),
            "k4821-3": ("K4821", 3, None),
            "DH01-000501": ("DH01", 501, None),
            "POD001-1000000": ("POD001", 1000000, None),
        }
        for text, parsed in expect.items():
            with self.subTest(text=text):
                self.assertEqual(lookup.parse(text), lookup.CaseQuery(*parsed))

    def test_text_that_is_no_case_number_is_left_to_the_name_search(self):
        for text in ("", None, "Ramesh", "POD001697", "2026-01-01", "POD001-", "-697", "697/", "१२३"):
            with self.subTest(text=text):
                self.assertIsNone(lookup.parse(text))
                self.assertIsNone(lookup.submission_condition(text))
                self.assertIsNone(lookup.register_condition(text))

    def test_label(self):
        self.assertEqual(lookup.case_label("POD001-000697", 1), "POD001-000697")
        self.assertEqual(lookup.case_label("POD001-000697", None), "POD001-000697")
        self.assertEqual(lookup.case_label("POD001-000697", 2), "POD001-000697/2")
        self.assertEqual(lookup.case_label("POD001-000697", 1, "K4821-003"), "POD001-000697 [K4821-003]")
        self.assertEqual(lookup.case_label("POD001-000697", 3, "K4821-003"), "POD001-000697/3 [K4821-003]")
        self.assertIsNone(lookup.case_label(None, None, "K4821-003"))

    def test_search_text_carries_every_form(self):
        words = lookup.search_text(
            {"case_number": "POD001-000697", "interview_seq": 1, "phone_alias": "K4821-003"}, ["DH01-000697"]
        ).split()
        for word in ("POD001-000697", "POD001-000697/1", "POD001-697", "K4821-003", "K4821-3", "DH01-000697"):
            self.assertIn(word, words)
        self.assertEqual(lookup.search_text({"case_number": None}), "")


class CaseNumberLookupTests(AuthzFixtureMixin, BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        for sid, form, number, seq in (
            ("cn-a", "ta1", "AZTA01-000697", 1),
            ("cn-b", "ta1", "AZTA01-000697", 2),
            ("cn-x", "tb1", "AZTB01-000697", 1),
            ("cn-n", "ta1", None, None),
            ("cn-r", "ta1", "AZTA01-000700", 1),
        ):
            db.session.add(VaSubmissions(
                va_sid=sid, va_form_id=FORMS[form][0], va_submission_date=datetime(2026, 3, 1, 10, 0),
                va_odk_updatedat=datetime(2026, 3, 1, 10, 0), va_data_collector="Collector",
                va_instance_name=sid, va_uniqueid_real=sid, va_uniqueid_masked=f"MASK-{sid}",
                va_consent="yes", va_narration_language="English",
                va_deceased_age=42, va_deceased_gender="female", va_deceased_age_normalized_days=20000,
                va_summary=[], va_catcount={}, va_category_list=[],
                org_unit_id=cls.units["P1"].org_unit_id if form == "ta1" else None,
                org_unit_resolution=routing.RESOLUTION_FORM_FIELD if form == "ta1" else None,
                case_number=number, interview_seq=seq,
            ))
            db.session.flush()
            db.session.add(VaSubmissionWorkflow(
                va_sid=sid, workflow_state=WORKFLOW_REVIEWER_ELIGIBLE if sid == "cn-r" else WORKFLOW_READY_FOR_CODING,
                workflow_reason="test_seed", workflow_updated_by_role="vasystem",
            ))
        death = VaDeathRegister(
            project_id=TA, site_id=FORMS["ta1"][2], death_number=697, unique_id="AZTA01-000697",
            phone_alias="K4821-003", deceased_name="Asha Rao", has_deceased_name=True,
            deceased_sex="female", date_of_death=date(2026, 2, 20),
            registered_by=cls.users["interviewer_p1"].user_id, source="direct", status="submitted",
            va_sid="cn-a", org_unit_id=cls.units["P1"].org_unit_id,
        )
        db.session.add(death)
        db.session.flush()
        cls.death_id = death.death_id
        db.session.add(MapCaseNumberAlias(alias="DH01-000697", kind="old_unique_id", death_id=death.death_id))
        db.session.add(MapCaseNumberAlias(alias="K4821-003", kind="phone", death_id=death.death_id))
        db.session.commit()

    # -- the predicates -------------------------------------------------------

    def _sids(self, text):
        return set(db.session.scalars(
            sa.select(VaSubmissions.va_sid).where(VaSubmissions.va_sid.in_(SIDS), lookup.submission_condition(text))
        ))

    def test_numbers_aliases_and_old_ids_find_the_interviews(self):
        both = {"cn-a", "cn-b"}
        expect = {
            "AZTA01-000697": both, "azta01 697": both, "AZTA01 - 000697": both,
            "AZTA01-000697/1": {"cn-a"}, "AZTA01-000697/2": {"cn-b"}, "AZTA01-000697/3": set(),
            "K4821-003": both, "k4821-3": both, "K4821-003/2": {"cn-b"},
            "DH01-000697": both, "dh01-697": both,
            # A bare number names that number in every project; the caller's scope narrows it.
            "000697": {"cn-a", "cn-b", "cn-x"}, "697": {"cn-a", "cn-b", "cn-x"},
            "AZTB01-000697": {"cn-x"},
            "AZTA01-000698": set(), "K4821-004": set(), "ZZ99-000697": set(),
        }
        for text, sids in expect.items():
            with self.subTest(text=text):
                self.assertEqual(self._sids(text), sids)

    def test_register_condition(self):
        def deaths(text):
            return set(db.session.scalars(sa.select(VaDeathRegister.death_id).where(
                VaDeathRegister.death_id == self.death_id, lookup.register_condition(text))))

        for text in ("AZTA01-000697", "azta01 697", "697", "AZTA01-000697/2", "K4821-3", "DH01-000697"):
            with self.subTest(text=text):
                self.assertEqual(deaths(text), {self.death_id})
        for text in ("AZTA01-000698", "AZTB01-000697", "K4821-004", "698"):
            with self.subTest(text=text):
                self.assertEqual(deaths(text), set())

    def test_one_old_id_text_naming_two_cases_finds_both_within_scope(self):
        """An alias text may name several cases (unique per target): each
        keeps it, search returns every case it names, and the caller's
        scope still narrows the answer."""
        other = VaDeathRegister(
            project_id="AZTB01", site_id=FORMS["tb1"][2], death_number=697, unique_id="AZTB01-000697",
            deceased_name="Other case", has_deceased_name=True, deceased_sex="male",
            date_of_death=date(2026, 2, 21), registered_by=self.users["interviewer_p1"].user_id,
            source="direct", status="submitted", va_sid="cn-x",
        )
        db.session.add(other)
        db.session.flush()
        db.session.add(MapCaseNumberAlias(alias="DH01-000697", kind="old_unique_id", death_id=other.death_id))
        db.session.commit()
        self.assertEqual(set(db.session.scalars(sa.select(MapCaseNumberAlias.death_id).where(
            MapCaseNumberAlias.alias == "DH01-000697"))), {self.death_id, other.death_id})
        self.assertEqual(self._sids("DH01-000697"), {"cn-a", "cn-b", "cn-x"})
        self.assertEqual(set(db.session.scalars(sa.select(VaDeathRegister.death_id).where(
            lookup.register_condition("DH01-000697")))), {self.death_id, other.death_id})
        # Present for an admin, narrowed to the coder's own project.
        found = dm_submissions_page(self.users["admin"], search="DH01-000697", per_page=100)["data"]
        self.assertTrue({"cn-a", "cn-x"} <= {row["va_sid"] for row in found})
        self.assertEqual({r["va_sid"] for r in self._queue("DH01-000697").get_json()["forms"]} & set(SIDS),
                         {"cn-a", "cn-b"})

    # -- the queues -----------------------------------------------------------

    def _queue(self, q):
        self._login(str(self.users["coder_p1"].user_id))
        response = self.client.get("/api/v1/coding/available", query_string={"limit": 200, "q": q})
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
        return response

    def test_queue_search_finds_the_case_and_carries_the_fields(self):
        forms = {row["va_sid"]: row for row in self._queue("azta01 697").get_json()["forms"]}
        self.assertEqual(set(forms) & set(SIDS), {"cn-a", "cn-b"})
        self.assertEqual(
            {k: forms["cn-b"][k] for k in ("case_number", "interview_seq", "phone_alias")},
            {"case_number": "AZTA01-000697", "interview_seq": 2, "phone_alias": "K4821-003"},
        )
        self.assertEqual({r["va_sid"] for r in self._queue("K4821-3").get_json()["forms"]} & set(SIDS),
                         {"cn-a", "cn-b"})
        # The masked id still matches as text, and an unnumbered case carries nulls.
        unnumbered = [r for r in self._queue("MASK-cn-n").get_json()["forms"] if r["va_sid"] == "cn-n"]
        self.assertEqual(len(unnumbered), 1)
        self.assertEqual((unnumbered[0]["case_number"], unnumbered[0]["interview_seq"], unnumbered[0]["phone_alias"]),
                         (None, None, None))

    def test_out_of_scope_and_missing_numbers_answer_the_same(self):
        # Present first: AZTB01-000697 exists, and an admin's data-management search finds it.
        found = dm_submissions_page(self.users["admin"], search="AZTB01-000697", per_page=100)["data"]
        self.assertIn("cn-x", {row["va_sid"] for row in found})
        hidden, missing = self._queue("AZTB01-000697"), self._queue("AZTB01-000999")
        self.assertEqual(hidden.status_code, missing.status_code)
        self.assertEqual(hidden.get_json(), missing.get_json())
        self.assertEqual(hidden.get_json()["forms"], [])

    def test_review_queue_search_finds_the_case_by_number(self):
        self._login(str(self.users["reviewer_p1"].user_id))

        def found(q):
            response = self.client.get("/api/v1/reviewing/available", query_string={"limit": 200, "q": q})
            self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
            return {row["va_sid"]: row for row in response.get_json()["cases"] if row["va_sid"] in SIDS}

        rows = found("azta01 700")
        self.assertEqual(set(rows), {"cn-r"})
        self.assertEqual((rows["cn-r"]["case_number"], rows["cn-r"]["interview_seq"]), ("AZTA01-000700", 1))
        self.assertEqual(found("AZTA01-000701"), {})

    # -- data management --------------------------------------------------------

    def test_dm_search_and_rows(self):
        data = dm_submissions_page(self.users["dm_ta"], search="AZTA01-000697", per_page=100)["data"]
        rows = {row["va_sid"]: row for row in data}
        self.assertEqual(set(rows) & set(SIDS), {"cn-a", "cn-b"})
        self.assertEqual(rows["cn-a"]["case_label"], "AZTA01-000697 [K4821-003]")
        self.assertEqual(rows["cn-b"]["case_label"], "AZTA01-000697/2 [K4821-003]")
        for text in ("DH01-000697", "K4821-3", "AZTA01-000697/2"):
            with self.subTest(text=text):
                found = {r["va_sid"] for r in dm_submissions_page(self.users["dm_ta"], search=text, per_page=100)["data"]}
                self.assertTrue(found & {"cn-a", "cn-b"})
        # Outside dm_ta's project: nothing, as for a number that does not exist.
        self.assertEqual(dm_submissions_page(self.users["dm_ta"], search="AZTB01-000697", per_page=100)["data"], [])
        self.assertEqual(dm_submissions_page(self.users["dm_ta"], search="AZTB01-000999", per_page=100)["data"], [])
        # Before the backfill the masked id still finds the case; it has no label.
        unnumbered = dm_submissions_page(self.users["dm_ta"], search="MASK-cn-n", per_page=100)["data"]
        self.assertEqual([(r["va_sid"], r["case_label"]) for r in unnumbered], [("cn-n", None)])

    def test_export_appends_the_case_columns(self):
        text = dm_submissions_export_csv(self.users["dm_ta"], search="AZTA01-000697")
        reader = csv.DictReader(io.StringIO(text))
        header = reader.fieldnames
        # The existing columns keep their place; the new ones come last.
        self.assertEqual(header[:5], ["va_sid", "project_id", "site_id", "va_form_id", "va_uniqueid_masked"])
        self.assertEqual(header[-4], "org_unit_level_path")
        self.assertEqual(tuple(header[-3:]), CSV_EXPORT_CASE_NUMBER_HEADERS)
        rows = {row["va_sid"]: row for row in reader}
        self.assertEqual((rows["cn-b"]["case_number"], rows["cn-b"]["interview_seq"], rows["cn-b"]["phone_alias"]),
                         ("AZTA01-000697", "2", "K4821-003"))

    # -- page helpers -----------------------------------------------------------

    def test_sitepi_rows(self):
        report = get_sitepi_dashboard_data(TA, FORMS["ta1"][2])
        rows = {r["va_sid"]: r for r in report["submission_rows"]}
        self.assertTrue({"cn-a", "cn-b", "cn-n"} <= set(rows))
        self.assertEqual(rows["cn-a"]["case_label"], "AZTA01-000697 [K4821-003]")
        self.assertEqual(rows["cn-b"]["case_label"], "AZTA01-000697/2 [K4821-003]")
        for word in ("AZTA01-697", "K4821-3", "DH01-000697", "AZTA01-000697/1", "cn-a"):
            self.assertIn(word, rows["cn-a"]["case_search"].split())
        self.assertIsNone(rows["cn-n"]["case_label"])
        self.assertEqual(rows["cn-n"]["case_search"], "cn-n")

    def test_death_case_fields(self):
        missing = uuid.uuid4()
        found = lookup.death_case_fields([self.death_id, missing])
        self.assertEqual(found[self.death_id], {
            "case_number": "AZTA01-000697", "interview_seq": 1, "phone_alias": "K4821-003"})
        self.assertNotIn(missing, found)
