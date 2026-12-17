"""Training media uses the case token and rechecks source consent on delivery."""

import io
from datetime import UTC, datetime

import sqlalchemy as sa

from app import db
from app.models import MapTrainingCase, VaDeathRegister, VaSubmissionAttachments
from app.models.mas_training_corpus_media import TRAINING_CORPUS_MEDIA_FORM
from app.services import attachment_service
from app.services.attachment_store import StoreTarget, get_attachment_store
from tests.training_demo_fixtures import TrainingDemoTestBase


class TrainingCorpusMediaDeliveryTests(TrainingDemoTestBase):
    def test_shared_media_uses_case_access_and_checks_withdrawal_after_cache_hit(self):
        attachment = db.session.scalars(
            sa.select(VaSubmissionAttachments)
            .join(MapTrainingCase, MapTrainingCase.va_sid == VaSubmissionAttachments.va_sid)
            .where(MapTrainingCase.source_va_sid == "src-001")
        ).one()
        name = attachment_service.generate_storage_name("frozen.jpg")
        target = StoreTarget(TRAINING_CORPUS_MEDIA_FORM, name)
        store = get_attachment_store()
        store.put(target, io.BytesIO(b"frozen bytes"), content_type="image/jpeg")
        self.addCleanup(store.delete, target)
        attachment.training_media_name = name
        attachment.local_path = None
        db.session.commit()
        token = attachment.storage_name
        self.addCleanup(attachment_service.invalidate_attachment_record, token)
        url = f"/vaform/attachment/{token}"

        self._login(self.base_coder_id)
        self.assertEqual(self.client.get(url).status_code, 403)

        self._login(self.base_admin_id)
        response = self.client.get(url, headers={"Range": "bytes=0-5"})
        self.assertEqual(response.status_code, 206)
        self.assertEqual(response.get_data(), b"frozen")
        response.close()
        self.assertEqual(attachment_service.resolve_attachment_record(token).training_media_name, name)

        now = datetime.now(UTC)
        db.session.add(VaDeathRegister(
            project_id=self.BASE_PROJECT_ID,
            site_id=self.BASE_SITE_ID,
            death_number=990701,
            unique_id="FROZEN-WITHDRAWAL",
            deceased_name="Synthetic case",
            has_deceased_name=True,
            deceased_sex="female",
            date_of_death=now.date(),
            registered_by=self.base_admin_user.user_id,
            va_sid="src-001",
            consent_withdrawn_at=now,
        ))
        db.session.commit()
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertTrue(store.exists(target))
