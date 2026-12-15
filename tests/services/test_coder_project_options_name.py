"""The coder project menu shows the name admin edits (va_project_master),
not the copy va_research_projects took at first form sync."""
from datetime import datetime, timezone

from app import db
from app.models import VaForms, VaProjectMaster, VaResearchProjects, VaStatuses
from app.services.coder_dashboard_service import get_coder_project_options
from tests.base import BaseTestCase

FORM_ID = "BASE01BS0199"


class CoderProjectOptionsNameTests(BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._ensure_base_research_project_and_site()  # legacy name "Base Research Project"
        now = datetime.now(timezone.utc)
        db.session.add(VaForms(
            form_id=FORM_ID, project_id=cls.BASE_PROJECT_ID, site_id=cls.BASE_SITE_ID,
            odk_form_id="NAME_FORM", odk_project_id="1", form_type="WHO VA 2022",
            form_status=VaStatuses.active, form_registered_at=now, form_updated_at=now,
        ))
        db.session.commit()

    def test_uses_project_master_name(self):
        self.assertEqual(
            get_coder_project_options([FORM_ID]),
            [{"project_id": self.BASE_PROJECT_ID, "project_name": "Base Test Project"}],
        )

    def test_rename_reaches_legacy_copy(self):
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        legacy = db.session.get(VaResearchProjects, self.BASE_PROJECT_ID)
        self.assertEqual(legacy.project_name, "Base Research Project")
        project.project_name = "Renamed Project"
        project.project_status = VaStatuses.deactive
        db.session.flush()
        db.session.refresh(legacy)
        self.assertEqual(legacy.project_name, "Renamed Project")
        self.assertEqual(legacy.project_nickname, project.project_nickname)
        self.assertEqual(legacy.project_status, VaStatuses.deactive)
        db.session.rollback()
