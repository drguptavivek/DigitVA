"""Sign-in API (/api/v1/auth) and the device credential across /api/v1 (beads digitva-kmk.1, digitva-ad02).

Contract: .tasks/2026-09-30-android-collection-app.md ("API contract").
Covers enrolment, sign-in (password, second factor, grant, revoked device,
rate limit), refresh rotation and reuse, grant withdrawal, bearer scoping
(never outside /api/v1, a cookie works wherever a bearer does), the access body,
idempotent upload, scope refusals, superseded copies, the outstanding-work
report, the admin endpoints (admin only, CSRF) and that no credential
reaches the logs. Hardening (bead digitva-kmk.6): body caps and answer
bounds, the absolute session cap, device-bound refresh, retired-token reuse
(``refresh_reused``, never ``session_revoked``) and the lost-response grace
window, the second-factor lockout and refusal audit, device units and
translations, outstanding draft ids, and the enrolment QR URL check.
Offline cases (bead digitva-kmk.4): the case download (scope, states,
masking, prefill, paging), idempotent offline registration, attempts and
visits, registration before upload, and outstanding registration ids.
Expo backend (bead digitva-p6fs.24): the case list is the browser worklist
of one project (identical rows), case detail (full contacts, worklist scope,
no-store, the browser body plus prefill), the required ``project_id``,
the multi-project bootstrap and a session that lasts while any project grant
remains; the owner access rules (several units and projects, a wider grant
beside a unit grant, ``va_sid`` for the submitting interviewer only, list tie-breaks).
"""
import hashlib
import json
import logging
import uuid
from datetime import UTC, date, datetime, timedelta, timezone
from unittest import mock

import pyotp
import sqlalchemy as sa
from flask import g
from flask.testing import FlaskClient

from app import db, limiter
from app.models import (
    AuthDevice,
    AuthDeviceEnrolmentCode,
    AuthDeviceSession,
    AuthSecurityEvent,
    AuthTotp,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaDeathRegister,
    VaForms,
    VaProjectMaster,
    VaProjectSites,
    VaSiteMaster,
    VaStatuses,
    VaSubmissions,
    VaUserAccessGrants,
    VaWebIntakeDraft,
)
from app.models.map_user_notifications import MapUserNotification
from app.models.va_submission_payload_versions import VaSubmissionPayloadVersion
from app.services import device_auth_service as devices
from app.services import totp_service
from app.services import web_intake_service as intake_svc
from app.services.runtime_form_sync_service import _ensure_legacy_project_site_rows
from app.services.workflow.definition import WORKFLOW_CODER_FINALIZED, WORKFLOW_CONSENT_REFUSED
from app.services.workflow.state_store import (
    get_submission_workflow_state,
    set_submission_workflow_state,
)
from tests.base import BaseTestCase

PASSWORD = "DeviceApi123!"
API = "/api/v1/auth"
ME_ACCESS = "/api/v1/me/access"
INTAKE = "/api/v1/intake"


def _complete_answers():
    return {
        "Id10013": "yes",
        "Id10017": "Bina",
        "Id10018": "Sahu",
        "Id10019": "female",
        "Id10023": (date.today() - timedelta(days=5)).isoformat(),
        "finalAgeInYears": "71",
        "narr_language": "english",
    }


class _FreshGClient(FlaskClient):
    """The suite keeps one app context for the whole session, so ``g`` (and
    Flask-Login's cached user on it) outlives a request. Production pushes a
    fresh ``g`` per request; so does this client, or a bearer request would
    reuse the previous request's user and ``g.device_session``."""

    def open(self, *args, **kwargs):
        g.pop("_login_user", None)
        g.pop("device_session", None)
        return super().open(*args, **kwargs)


class DeviceApiTests(BaseTestCase):
    PROJECT_ID = "DEV01"
    SITE_ID = "DV01"
    OTHER_PROJECT_ID = "DEV02"
    OTHER_SITE_ID = "DV02"

    @classmethod
    def _make_project(cls, project_id, site_id, now):
        db.session.add(VaProjectMaster(
            project_id=project_id, project_code=project_id, project_name=f"Device {project_id}",
            project_nickname=project_id, project_status=VaStatuses.active,
            project_registered_at=now, project_updated_at=now, web_intake_mode="both",
        ))
        cls._make_site(project_id, site_id, now)

    @classmethod
    def _make_site(cls, project_id, site_id, now):
        """An active site of *project_id* with its web intake form."""
        db.session.add(VaSiteMaster(
            site_id=site_id, site_name=f"Site {site_id}", site_abbr=site_id,
            site_status=VaStatuses.active, site_registered_at=now, site_updated_at=now,
        ))
        db.session.flush()
        db.session.add(VaProjectSites(
            project_id=project_id, site_id=site_id, project_site_status=VaStatuses.active,
            project_site_registered_at=now, project_site_updated_at=now,
        ))
        db.session.flush()
        _ensure_legacy_project_site_rows(project_id, site_id)
        db.session.add(VaForms(
            form_id=f"{project_id}{site_id}01"[:12], project_id=project_id, site_id=site_id,
            odk_form_id=f"ODK_{project_id}", odk_project_id="7", form_type="WHO VA 2022",
            form_source="odk", form_status=VaStatuses.active, form_registered_at=now,
            form_updated_at=now,
        ))
        db.session.flush()

    @classmethod
    def _grant(cls, user, project_id):
        grant = VaUserAccessGrants(
            user_id=user.user_id, role=VaAccessRoles.interviewer,
            scope_type=VaAccessScopeTypes.project, project_id=project_id,
            notes="device api test grant", grant_status=VaStatuses.active,
        )
        db.session.add(grant)
        db.session.flush()
        return grant

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        cls._make_project(cls.PROJECT_ID, cls.SITE_ID, now)
        cls._make_project(cls.OTHER_PROJECT_ID, cls.OTHER_SITE_ID, now)
        cls.interviewer = cls._get_or_make_user("device.interviewer@test.local", PASSWORD)
        cls.teammate = cls._get_or_make_user("device.teammate@test.local", PASSWORD)
        cls.outsider = cls._get_or_make_user("device.outsider@test.local", PASSWORD)
        cls.grant = cls._grant(cls.interviewer, cls.PROJECT_ID)
        cls._grant(cls.interviewer, cls.OTHER_PROJECT_ID)
        cls._grant(cls.teammate, cls.PROJECT_ID)
        db.session.commit()

    def setUp(self):
        super().setUp()
        limiter.reset()
        self.client = _FreshGClient(self.app, self.app.response_class, use_cookies=True)
        # refresh token -> the device it was issued to, so _refresh can
        # present the device credentials a refresh now requires.
        self._device_for = {}

    # ── helpers ────────────────────────────────────────────────────────────

    def _code(self, project_id=None, **kwargs):
        _row, code = devices.create_enrolment_code(
            project_id or self.PROJECT_ID, actor=self.base_admin_user, **kwargs
        )
        db.session.commit()
        return code

    def _enrol(self, code=None):
        response = self.client.post(f"{API}/enroll", json={
            "code": code or self._code(), "device_name": "Field phone 1",
            "platform": "android", "app_version": "0.1.0",
        })
        self.assertEqual(response.status_code, 201, response.get_json())
        return response.get_json()

    def _sign_in(self, device, email="device.interviewer@test.local", password=PASSWORD, **extra):
        return self.client.post(f"{API}/sessions", json={
            "device_id": device["device_id"], "device_secret": device["device_secret"],
            "email": email, "password": password, **extra,
        })

    def _session(self, device=None, **kwargs):
        device = device or self._enrol()
        response = self._sign_in(device, **kwargs)
        self.assertEqual(response.status_code, 201, response.get_json())
        tokens = response.get_json()
        self._device_for[tokens["refresh_token"]] = device
        return device, tokens

    @staticmethod
    def _bearer(tokens):
        return {"Authorization": f"Bearer {tokens['access_token']}"}

    def _refresh(self, refresh_token, device=None, **extra):
        device = device or self._device_for.get(refresh_token) or {}
        response = self.client.post(f"{API}/sessions/refresh", json={
            "refresh_token": refresh_token, "device_id": device.get("device_id"),
            "device_secret": device.get("device_secret"), **extra,
        })
        if response.status_code == 200:
            self._device_for[response.get_json()["refresh_token"]] = device
        return response

    def _units(self, project_id, headers):
        return self.client.get(f"/api/v1/organization/{project_id}/units", query_string={"role": "interviewer"},
                               headers=headers)

    def _bootstrap(self, headers):
        """What the removed device bootstrap served, from its replacements: the
        interviewer projects of ``/me/access``, each with its form options and
        prefill policy."""
        access = self.client.get(ME_ACCESS, headers=headers).get_json()
        projects = []
        for entry in access["projects"]:
            if not any(g["role"] == "interviewer" for g in entry["grants"]):
                continue
            pid = entry["project_id"]
            projects.append({
                "project_id": pid, "project_name": entry["project_name"], "sites": entry["sites"],
                "form_options": self.client.get(f"/api/v1/organization/{pid}/form-options", headers=headers).get_json(),
                "prefill_policy": self.client.get(f"{INTAKE}/projects/{pid}/prefill-policy", headers=headers).get_json(),
            })
        return {"user": access["user"], "projects": projects}

    def _upload(self, tokens, client_draft_id=None, **body):
        payload = {
            "client_draft_id": str(client_draft_id or uuid.uuid4()),
            "site_id": self.SITE_ID,
            "draft": {"schemaVersion": 1, "formVersion": "2022", "id": "local-1",
                      "instrumentId": "va_who_2022", "instrumentVersion": "2023072701",
                      "currentSection": "consented", "createdAt": "2026-09-30T08:00:00+00:00",
                      "updatedAt": "2026-09-30T09:00:00+00:00", "data": _complete_answers()},
            "completion": {"valid": True, "issues": []},
            "project_id": self.PROJECT_ID,
        }
        payload.update(body)
        # The answers travel as exact JSON text plus its hash (digitva-2bxa);
        # a test may pass either field itself to break the pair.
        answers = json.dumps(payload["draft"].pop("data", {}), separators=(",", ":"))
        payload.setdefault("answers_json", answers)
        if isinstance(payload["answers_json"], str):
            payload.setdefault("answers_sha256", hashlib.sha256(payload["answers_json"].encode()).hexdigest())
        return self.client.post(f"{INTAKE}/submissions", json=payload, headers=self._bearer(tokens))

    # ── enrolment ──────────────────────────────────────────────────────────

    def test_enrol_returns_a_device_secret_stored_only_hashed(self):
        body = self._enrol()
        self.assertEqual(body["project"], {"project_id": self.PROJECT_ID, "name": f"Device {self.PROJECT_ID}"})
        self.assertTrue(body["server_time"])
        device = db.session.get(AuthDevice, uuid.UUID(body["device_id"]))
        self.assertEqual(device.secret_hash, hashlib.sha256(body["device_secret"].encode()).hexdigest())
        self.assertNotEqual(device.secret_hash, body["device_secret"])

    def test_enrol_stores_the_client_device_uuid_and_looks_it_up_per_session(self):
        client_uuid = str(uuid.uuid4())
        body = self.client.post(f"{API}/enroll", json={
            "code": self._code(), "device_name": "Plus phone", "platform": "android",
            "client_device_uuid": client_uuid.upper(),
        }).get_json()
        device = db.session.get(AuthDevice, uuid.UUID(body["device_id"]))
        self.assertEqual(str(device.client_device_uuid), client_uuid)
        tokens = self._sign_in(body).get_json()
        session = devices.resolve_access_token(tokens["access_token"])[0]
        self.assertEqual(devices.device_for_client_uuid(session, client_uuid).device_id, device.device_id)
        self.assertIsNone(devices.device_for_client_uuid(session, str(uuid.uuid4())))
        self.assertIsNone(devices.device_for_client_uuid(session, None))
        # A plain enrolment leaves it NULL.
        plain = db.session.get(AuthDevice, uuid.UUID(self._enrol()["device_id"]))
        self.assertIsNone(plain.client_device_uuid)

    def test_enrol_refuses_a_bad_client_device_uuid_without_burning_the_code(self):
        code = self._code()
        for bad in ("not-a-uuid", 7, ["x"], ""):
            response = self.client.post(f"{API}/enroll", json={
                "code": code, "device_name": "Plus phone", "platform": "android", "client_device_uuid": bad,
            })
            self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"))
        self._enrol(code)  # the single-use code is still good

    def test_re_enrolling_the_same_install_adds_a_row_with_the_same_uuid(self):
        client_uuid = uuid.uuid4()
        ids = [
            self.client.post(f"{API}/enroll", json={
                "code": self._code(), "device_name": "Plus phone", "platform": "android",
                "client_device_uuid": str(client_uuid),
            }).get_json()["device_id"]
            for _ in range(2)
        ]
        self.assertNotEqual(*ids)
        rows = db.session.scalars(sa.select(AuthDevice).where(AuthDevice.client_device_uuid == client_uuid)).all()
        self.assertEqual({str(r.device_id) for r in rows}, set(ids))

    def test_enrol_refuses_unknown_expired_used_and_revoked_codes_alike(self):
        def enrol(code):
            return self.client.post(f"{API}/enroll", json={
                "code": code, "device_name": "p", "platform": "android", "app_version": "1"})

        self.assertEqual(enrol("not-a-real-code").get_json()["code"], "enrolment_invalid")

        used = self._code()
        self._enrol(used)
        response = enrol(used)
        self.assertEqual((response.status_code, response.get_json()["code"]), (404, "enrolment_invalid"))

        expired = self._code()
        db.session.execute(sa.update(AuthDeviceEnrolmentCode).where(
            AuthDeviceEnrolmentCode.code_hash == devices.hash_token(expired)
        ).values(expires_at=datetime.now(UTC) - timedelta(seconds=1)))
        db.session.commit()
        self.assertEqual(enrol(expired).status_code, 404)

        revoked = self._code()
        db.session.execute(sa.update(AuthDeviceEnrolmentCode).where(
            AuthDeviceEnrolmentCode.code_hash == devices.hash_token(revoked)
        ).values(revoked_at=datetime.now(UTC)))
        db.session.commit()
        self.assertEqual(enrol(revoked).status_code, 404)

    def test_enrol_code_with_max_uses_enrols_that_many_devices(self):
        code = self._code(max_uses=2)
        first, second = self._enrol(code), self._enrol(code)
        self.assertNotEqual(first["device_id"], second["device_id"])
        response = self.client.post(f"{API}/enroll", json={
            "code": code, "device_name": "p3", "platform": "android", "app_version": "1"})
        self.assertEqual(response.status_code, 404)

    # ── sessions ───────────────────────────────────────────────────────────

    def test_sign_in_returns_the_contract_token_shape(self):
        _device, tokens = self._session()
        self.assertEqual(
            set(tokens), {"access_token", "access_expires_at", "refresh_token", "refresh_expires_at", "user",
             "terms_required", "access"}
        )
        self.assertIs(tokens["terms_required"], False)
        self.assertEqual(tokens["user"]["user_id"], str(self.interviewer.user_id))
        self.assertEqual(tokens["user"]["email"], "device.interviewer@test.local")
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(row.access_hash, devices.hash_token(tokens["access_token"]))
        self.assertEqual(row.refresh_hash, devices.hash_token(tokens["refresh_token"]))

    def test_sign_in_refuses_a_wrong_device_secret(self):
        device = self._enrol()
        response = self._sign_in({**device, "device_secret": "wrong"})
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "device_invalid"))

    def test_sign_in_refuses_a_wrong_password_and_audits_it(self):
        device = self._enrol()
        response = self._sign_in(device, password="wrong-password")
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "invalid_credentials"))
        event = db.session.scalar(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.event_type == "device_session_failed",
            AuthSecurityEvent.user_id == self.interviewer.user_id,
        ))
        self.assertIsNotNone(event)
        self.assertEqual(event.detail, {"device_id": device["device_id"], "reason": "invalid_credentials"})

    def _enrol_totp(self, user):
        secret = totp_service.begin_enrolment(user)["secret"]
        self.assertTrue(totp_service.confirm_enrolment(user, pyotp.TOTP(secret).now()))
        db.session.execute(sa.update(AuthTotp).where(AuthTotp.user_id == user.user_id).values(last_used_step=None))
        db.session.commit()
        return secret

    def test_password_sign_in_ignores_historical_totp_and_recovery_codes(self):
        """A native password login is complete even for legacy TOTP users."""
        self._enrol_totp(self.interviewer)
        codes = totp_service.generate_recovery_codes(self.interviewer)
        db.session.commit()
        before = totp_service.remaining_recovery_code_count(self.interviewer.user_id)
        device = self._enrol()

        self.assertEqual(self._sign_in(device, otp="000000").status_code, 201)
        self.assertEqual(self._sign_in(device, otp=codes[0]).status_code, 201)
        self.assertEqual(totp_service.remaining_recovery_code_count(self.interviewer.user_id), before)

    def test_repeated_old_otp_does_not_lock_native_password_sign_in(self):
        self._enrol_totp(self.interviewer)
        device = self._enrol()
        statuses = [self._sign_in(device, otp="000000").status_code for _ in range(5)]
        self.assertEqual(statuses, [201] * 5)
        lockouts = db.session.scalars(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.user_id == self.interviewer.user_id,
            AuthSecurityEvent.event_type == "second_factor_lockout")).all()
        self.assertEqual(lockouts, [])

    def test_post_password_refusals_are_audited_without_secrets(self):
        device = self._enrol()
        user = self.teammate
        cases = [
            ("email_verified", False, "email_unverified"),
        ]
        for attribute, value, code in cases:
            original = getattr(user, attribute)
            setattr(user, attribute, value)
            db.session.commit()
            try:
                response = self._sign_in(device, email="device.teammate@test.local")
                self.assertEqual(response.get_json()["code"], code)
            finally:
                setattr(user, attribute, original)
                db.session.commit()
        with mock.patch.object(devices, "should_block_non_admin_after_cutoff", return_value=True):
            self.assertEqual(self._sign_in(device, email="device.teammate@test.local").get_json()["code"], "maintenance")
        events = db.session.scalars(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.user_id == user.user_id,
            AuthSecurityEvent.event_type == "device_session_failed",
        ).order_by(AuthSecurityEvent.occurred_at)).all()
        self.assertEqual(
            [e.detail["reason"] for e in events],
            ["email_unverified", "maintenance"],
        )
        for event in events:
            self.assertEqual(set(event.detail), {"device_id", "reason"})

    def _failed_events(self, device_id):
        return db.session.scalars(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.event_type == "device_session_failed",
            AuthSecurityEvent.detail["device_id"].astext == device_id,
        )).all()

    def test_a_sign_in_on_a_revoked_device_is_logged_and_audited(self):
        device = self._enrol()
        db.session.get(AuthDevice, uuid.UUID(device["device_id"])).revoked_at = datetime.now(UTC)
        db.session.commit()
        with self.assertLogs(devices.log.name, level="WARNING") as captured:
            response = self._sign_in(device)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "device_revoked"))
        (event,) = self._failed_events(device["device_id"])
        self.assertEqual(event.detail, {"device_id": device["device_id"], "reason": "device_revoked"})
        self.assertIsNone(event.user_id)  # refused before the credentials are read
        line = "\n".join(captured.output)
        self.assertIn(f"device sign-in refused | device={device['device_id']} | reason=device_revoked", line)
        self.assertNotIn("device.interviewer@test.local", line)

    def test_a_sign_in_over_the_device_limit_is_logged_and_audited(self):
        device = self._enrol()
        with mock.patch.object(devices, "MAX_ACTIVE_USER_DEVICES", 0), \
                self.assertLogs(devices.log.name, level="WARNING") as captured:
            response = self._sign_in(device)
        self.assertEqual((response.status_code, response.get_json()["code"]), (409, "device_limit"))
        (event,) = self._failed_events(device["device_id"])
        self.assertEqual(event.detail, {"device_id": device["device_id"], "reason": "device_limit"})
        self.assertEqual(event.user_id, self.interviewer.user_id)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(AuthDeviceSession).where(
            AuthDeviceSession.device_id == uuid.UUID(device["device_id"]))), 0)
        line = "\n".join(captured.output)
        self.assertIn(f"device sign-in refused | device={device['device_id']} | reason=device_limit", line)
        self.assertNotIn("device.interviewer@test.local", line)

    def test_device_limit_lists_the_accounts_phones_and_replace_signs_one_out(self):
        phones = [self._session() for _ in range(3)]
        _other_device, other_tokens = self._session(email="device.teammate@test.local")
        fourth = self._enrol()

        refused = self._sign_in(fourth)

        self.assertEqual((refused.status_code, refused.get_json()["code"]), (409, "device_limit"))
        listed = {item["device_id"] for item in refused.get_json()["devices"]}
        self.assertEqual(listed, {device["device_id"] for device, _tokens in phones})
        self.assertNotIn(_other_device["device_id"], listed)
        mine_wrong = self._sign_in(fourth, replace_device_id=fourth["device_id"])
        self.assertEqual((mine_wrong.status_code, mine_wrong.get_json()["fields"]), (400, ["replace_device_id"]))
        theirs = self._sign_in(fourth, replace_device_id=_other_device["device_id"])
        self.assertEqual(theirs.status_code, 400)

        response = self._sign_in(fourth, replace_device_id=phones[0][0]["device_id"])

        self.assertEqual(response.status_code, 201, response.get_json())
        ended = self._refresh(phones[0][1]["refresh_token"])
        self.assertEqual((ended.status_code, ended.get_json()["code"]), (401, "session_ended"))
        self.assertIsNotNone(devices.resolve_access_token(other_tokens["access_token"]))

    def test_replace_below_the_device_limit_is_ignored(self):
        device, tokens = self._session()
        response = self._sign_in(self._enrol(), replace_device_id=device["device_id"])
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertIsNotNone(devices.resolve_access_token(tokens["access_token"]))

    def test_sign_in_needs_an_interviewer_grant_in_some_project(self):
        device = self._enrol()
        response = self._sign_in(device, email="device.outsider@test.local")
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "no_interviewer_grant"))

    def _worker(self, email, *roles, project_id=None):
        """A user with one active project-scope grant per role in *roles*."""
        user = self._get_or_make_user(email, PASSWORD)
        grants = [
            VaUserAccessGrants(
                user_id=user.user_id, role=role, scope_type=VaAccessScopeTypes.project,
                project_id=project_id or self.PROJECT_ID, notes="device api test grant",
                grant_status=VaStatuses.active,
            )
            for role in roles
        ]
        db.session.add_all(grants)
        db.session.commit()
        return user, grants

    def test_coding_roles_without_an_interviewer_grant_sign_in_and_refresh(self):
        device = self._enrol()
        for role in (VaAccessRoles.coder, VaAccessRoles.coding_tester, VaAccessRoles.reviewer):
            email = f"device.{role.value}.only@test.local"
            self._worker(email, role)
            _device, tokens = self._session(device, email=email)
            access = tokens["access"]
            granted = [g["role"] for p in access["projects"] for g in p["grants"]]
            self.assertEqual(granted, [role.value])
            refreshed = self._refresh(tokens["refresh_token"])
            self.assertEqual(refreshed.status_code, 200, refreshed.get_json())
            me = self.client.get("/api/v1/me/access", headers=self._bearer(refreshed.get_json()))
            self.assertEqual(me.status_code, 200)
            self.assertEqual(me.get_json()["projects"][0]["grants"][0]["role"], role.value)

    def test_other_roles_alone_do_not_open_a_device_session(self):
        device = self._enrol()
        for role in (VaAccessRoles.collaborator, VaAccessRoles.data_manager):
            email = f"device.{role.value}.only@test.local"
            self._worker(email, role)
            response = self._sign_in(device, email=email)
            self.assertEqual(
                (response.status_code, response.get_json()["code"]), (403, "no_interviewer_grant"))

    def test_withdrawn_coder_grant_revokes_the_session_at_refresh(self):
        email = "device.coder.revoked@test.local"
        _user, (grant,) = self._worker(email, VaAccessRoles.coder)
        device, tokens = self._session(email=email)
        grant.grant_status = VaStatuses.deactive
        db.session.commit()
        gone = self._refresh(tokens["refresh_token"])
        self.assertEqual((gone.status_code, gone.get_json()["code"]), (401, "session_revoked"))
        refused = self._sign_in(device, email=email)
        self.assertEqual((refused.status_code, refused.get_json()["code"]), (403, "no_interviewer_grant"))

    def test_interviewer_with_web_intake_off_signs_in_on_a_coder_grant_elsewhere(self):
        email = "device.intake.off@test.local"
        _user, _grants = self._worker(email, VaAccessRoles.interviewer)
        _user, (coder,) = self._worker(email, VaAccessRoles.coder, project_id=self.OTHER_PROJECT_ID)
        project = db.session.get(VaProjectMaster, self.PROJECT_ID)
        project.web_intake_mode = "off"
        db.session.commit()
        self.addCleanup(self._set_intake_mode, self.PROJECT_ID, "both")
        device, tokens = self._session(email=email)
        self.assertEqual(self._refresh(tokens["refresh_token"]).status_code, 200)
        # Without the coder grant the intake-off interviewer has nothing to open,
        # and is told collection is off rather than that no access exists.
        coder.grant_status = VaStatuses.deactive
        db.session.commit()
        refused = self._sign_in(device, email=email)
        self.assertEqual((refused.status_code, refused.get_json()["code"]), (403, "project_intake_off"))
        # A user with no interviewer grant at all keeps the old code.
        other = self._sign_in(device, email="device.outsider@test.local")
        self.assertEqual((other.status_code, other.get_json()["code"]), (403, "no_interviewer_grant"))

    def _set_intake_mode(self, project_id, mode):
        db.session.get(VaProjectMaster, project_id).web_intake_mode = mode
        db.session.commit()

    def test_sign_in_refused_on_a_revoked_device(self):
        device = self._enrol()
        devices.revoke_device(db.session.get(AuthDevice, uuid.UUID(device["device_id"])), actor=self.base_admin_user)
        db.session.commit()
        response = self._sign_in(device)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "device_revoked"))

    def _sign_in_from(self, ip, device, **kwargs):
        self.client.environ_base["REMOTE_ADDR"] = ip
        try:
            return self._sign_in(device, **kwargs).status_code
        finally:
            self.client.environ_base.pop("REMOTE_ADDR", None)

    def test_sign_in_is_rate_limited_per_device_not_only_per_ip(self):
        device_a, device_b = self._enrol(), self._enrol()
        statuses = [self._sign_in_from("10.0.0.1", device_a, password="wrong") for _ in range(10)]
        self.assertEqual(statuses, [401] * 10)
        # A fresh IP: device A is still limited, device B is not.
        self.assertEqual(self._sign_in_from("10.0.0.2", device_a, password="wrong"), 429)
        self.assertEqual(self._sign_in_from("10.0.0.2", device_b, password="wrong"), 401)

    def test_sign_in_is_rate_limited_per_account(self):
        attempts = []
        for n in range(21):
            # Through the service: /enroll's own per-IP limit is not under test.
            row, secret = devices.enrol_device(self._code(), device_name=f"p{n}", platform="android", app_version="1")
            db.session.commit()
            device = {"device_id": str(row.device_id), "device_secret": secret}
            attempts.append(self._sign_in_from(f"10.0.1.{n}", device, password="wrong"))
        self.assertEqual(attempts[:20], [401] * 20)
        self.assertEqual(attempts[20], 429)

    # ── sign-in by mobile number (digitva-kmoy) ───────────────────────────

    @staticmethod
    def _new_number():
        return "9" + uuid.uuid4().int.__str__()[:9]

    def _mobile_interviewer(self, *, redeemed=True):
        from app.models import VaUsers

        number = self._new_number()
        user = VaUsers(
            user_id=uuid.uuid4(), name="Mobile Interviewer", email=None, phone=number,
            mobile_login=number, vacode_language=["English"], permission={},
            landing_page="coder", pw_reset_t_and_c=True, email_verified=False,
            mobile_verified_at=datetime.now(UTC) if redeemed else None,
            user_status=VaStatuses.active,
        )
        user.set_password(PASSWORD)
        db.session.add(user)
        db.session.flush()
        self._grant(user, self.PROJECT_ID)
        db.session.commit()
        return user

    def test_sign_in_by_mobile_number_in_any_typed_format(self):
        user = self._mobile_interviewer()
        device = self._enrol()
        for typed in (user.mobile_login, f"+91 {user.mobile_login[:5]} {user.mobile_login[5:]}"):
            with self.subTest(typed=typed):
                response = self._sign_in(device, email=typed)
                self.assertEqual(response.status_code, 201, response.get_json())
                self.assertEqual(response.get_json()["user"]["user_id"], str(user.user_id))

    def test_email_account_with_a_unique_number_signs_in_by_either(self):
        number = self._new_number()
        self.teammate.phone = number
        self.teammate.mobile_login = number
        db.session.commit()
        try:
            device = self._enrol()
            self.assertEqual(self._sign_in(device, email=f"0{number}").status_code, 201)
            self.assertEqual(self._sign_in(device, email="device.teammate@test.local").status_code, 201)
        finally:
            self.teammate.phone = None
            self.teammate.mobile_login = None
            db.session.commit()

    def test_unknown_shared_invalid_and_unredeemed_numbers_are_indistinguishable(self):
        shared = self._new_number()
        self.outsider.phone = f"+91{shared}"  # held only as free text, never a sign-in number
        db.session.commit()
        unredeemed = self._mobile_interviewer(redeemed=False)
        device = self._enrol()
        answers = set()
        for typed in (self._new_number(), shared, "12345", "not a number", unredeemed.mobile_login):
            with self.subTest(typed=typed):
                response = self._sign_in(device, email=typed)
                answers.add((response.status_code, json.dumps(response.get_json(), sort_keys=True)))
        self.assertEqual(len(answers), 1, answers)
        status, body = answers.pop()
        self.assertEqual(status, 401)
        self.assertEqual(json.loads(body)["code"], "invalid_credentials")
        self.outsider.phone = None
        db.session.commit()

    def test_mobile_sign_in_is_rate_limited_on_the_canonical_number(self):
        user = self._mobile_interviewer()
        attempts = []
        for n in range(21):
            row, secret = devices.enrol_device(self._code(), device_name=f"m{n}", platform="android", app_version="1")
            db.session.commit()
            device = {"device_id": str(row.device_id), "device_secret": secret}
            typed = user.mobile_login if n % 2 else f"+91 {user.mobile_login}"
            attempts.append(self._sign_in_from(f"10.0.2.{n}", device, email=typed, password="wrong"))
        self.assertEqual(attempts[:20], [401] * 20)
        self.assertEqual(attempts[20], 429)

    # ── refresh ────────────────────────────────────────────────────────────

    def test_refresh_rotates_and_the_old_token_is_dead(self):
        _device, tokens = self._session()
        rotated = self._refresh(tokens["refresh_token"])
        self.assertEqual(rotated.status_code, 200, rotated.get_json())
        new = rotated.get_json()
        self.assertNotEqual(new["refresh_token"], tokens["refresh_token"])
        self.assertNotEqual(new["access_token"], tokens["access_token"])
        # The new access token works, the old one does not.
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(new)).status_code, 200)
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(tokens)).status_code, 401)

    def test_refresh_records_the_reported_app_version(self):
        device, tokens = self._session()
        stored = db.session.get(AuthDevice, uuid.UUID(device["device_id"]))
        before = stored.app_version
        self.assertNotEqual(before, "2.4.1")
        self.assertEqual(self._refresh(tokens["refresh_token"], app_version="2.4.1").status_code, 200)
        db.session.expire_all()
        self.assertEqual(db.session.get(AuthDevice, uuid.UUID(device["device_id"])).app_version, "2.4.1")

    def _age_rotation(self, user, seconds=120):
        """Move the session's last rotation out of the grace window."""
        db.session.execute(sa.update(AuthDeviceSession).where(
            AuthDeviceSession.user_id == user.user_id
        ).values(refreshed_at=datetime.now(UTC) - timedelta(seconds=seconds)))
        db.session.commit()

    def test_reusing_a_rotated_refresh_token_revokes_the_session_as_reuse_not_revocation(self):
        device, tokens = self._session()
        new = self._refresh(tokens["refresh_token"]).get_json()
        self._age_rotation(self.interviewer)
        reused = self._refresh(tokens["refresh_token"], device)
        self.assertEqual((reused.status_code, reused.get_json()["code"]), (401, "refresh_reused"))
        # The whole session is gone: the attacker's or the owner's newer tokens
        # too, and they keep answering refresh_reused, never session_revoked
        # (the only code on which the app wipes the interviewer's store).
        again = self._refresh(new["refresh_token"])
        self.assertEqual((again.status_code, again.get_json()["code"]), (401, "refresh_reused"))
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(new)).status_code, 401)
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(row.revoked_reason, "refresh_reuse")

    def test_any_of_the_last_retired_refresh_tokens_is_reuse(self):
        device, tokens = self._session()
        chain = [tokens["refresh_token"]]
        for _ in range(4):
            chain.append(self._refresh(chain[-1]).get_json()["refresh_token"])
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(len(row.retired_refresh_hashes), 4)
        self.assertEqual(row.retired_refresh_hashes[0], devices.hash_token(chain[-2]))
        # The oldest one, three rotations back from the previous one.
        reused = self._refresh(chain[0], device)
        self.assertEqual((reused.status_code, reused.get_json()["code"]), (401, "refresh_reused"))
        db.session.refresh(row)
        self.assertIsNotNone(row.revoked_at)

    def test_retired_hash_history_is_bounded(self):
        _device, tokens = self._session()
        token = tokens["refresh_token"]
        for _ in range(devices.RETIRED_REFRESH_KEEP + 3):
            token = self._refresh(token).get_json()["refresh_token"]
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(len(row.retired_refresh_hashes), devices.RETIRED_REFRESH_KEEP)

    def test_a_retry_within_the_grace_window_is_a_race_and_keeps_the_app_data(self):
        device, tokens = self._session()
        new = self._refresh(tokens["refresh_token"]).get_json()
        # The response was lost; the app retries with the token it still has.
        retry = self._refresh(tokens["refresh_token"], device)
        self.assertEqual((retry.status_code, retry.get_json()["code"]), (409, "refresh_retry_race"))
        # Revoked (the app never held the new pair), but not as session_revoked.
        again = self._refresh(new["refresh_token"])
        self.assertEqual((again.status_code, again.get_json()["code"]), (409, "refresh_retry_race"))
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(row.revoked_reason, "refresh_retry_race")

    def _fail_body_once(self):
        """Make the first reply-body build fail through the real 500 handler."""
        failing = mock.patch("app.routes.api.auth.build_access_summary", side_effect=[RuntimeError("boom"), {}])
        propagate = mock.patch.dict(self.app.config, {"PROPAGATE_EXCEPTIONS": False})
        return failing, propagate

    def test_a_failed_refresh_reply_does_not_commit_the_rotation(self):
        device, tokens = self._session()
        failing, propagate = self._fail_body_once()
        with failing, propagate:
            failed = self._refresh(tokens["refresh_token"], device)
            self.assertEqual((failed.status_code, failed.get_json()["code"]), (500, "server_error"))
            # The phone never saw the new pair, so its retry must still work.
            retry = self._refresh(tokens["refresh_token"], device)
        self.assertEqual(retry.status_code, 200, retry.get_json())
        db.session.expire_all()
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertIsNotNone(row)
        self.assertIsNone(row.revoked_at)

    def test_a_failed_sign_in_reply_does_not_commit_the_session(self):
        device = self._enrol()
        failing, propagate = self._fail_body_once()
        with failing, propagate:
            failed = self._sign_in(device)
            self.assertEqual((failed.status_code, failed.get_json()["code"]), (500, "server_error"))
            db.session.expire_all()
            count = lambda: db.session.scalar(sa.select(sa.func.count()).select_from(AuthDeviceSession).where(
                AuthDeviceSession.user_id == self.interviewer.user_id))
            self.assertEqual(count(), 0)
            retry = self._sign_in(device)
        self.assertEqual(retry.status_code, 201, retry.get_json())
        db.session.expire_all()
        self.assertEqual(count(), 1)

    def test_refresh_needs_the_session_device_credentials(self):
        device, tokens = self._session()
        other = self._enrol()
        for creds in ({}, {"device_id": device["device_id"]},
                      {"device_id": device["device_id"], "device_secret": "wrong"},
                      other):
            response = self._refresh(tokens["refresh_token"], creds or {"device_id": None})
            self.assertEqual((response.status_code, response.get_json()["code"]), (401, "device_invalid"), creds)
        # Nothing was revoked or rotated: the right device still refreshes.
        self.assertEqual(self._refresh(tokens["refresh_token"], device).status_code, 200)

    def test_a_retired_token_without_the_device_secret_revokes_nothing(self):
        device, tokens = self._session()
        new = self._refresh(tokens["refresh_token"]).get_json()
        self._age_rotation(self.interviewer)
        leaked = self._refresh(tokens["refresh_token"], {"device_id": device["device_id"], "device_secret": "x"})
        self.assertEqual(leaked.get_json()["code"], "device_invalid")
        self.assertEqual(self._refresh(new["refresh_token"]).status_code, 200)

    def test_session_past_the_absolute_cap_expires_without_revocation(self):
        _device, tokens = self._session()
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertLessEqual(row.refresh_expires_at, row.created_at + timedelta(days=90))
        db.session.execute(sa.update(AuthDeviceSession).where(
            AuthDeviceSession.session_id == row.session_id
        ).values(created_at=datetime.now(UTC) - timedelta(days=91)))
        db.session.commit()
        response = self._refresh(tokens["refresh_token"])
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "session_expired"))
        db.session.refresh(row)
        self.assertIsNone(row.revoked_at)

    def test_sliding_refresh_expiry_is_clamped_to_the_cap(self):
        _device, tokens = self._session()
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        created = datetime.now(UTC) - timedelta(days=80)
        db.session.execute(sa.update(AuthDeviceSession).where(
            AuthDeviceSession.session_id == row.session_id).values(created_at=created))
        db.session.commit()
        body = self._refresh(tokens["refresh_token"]).get_json()
        self.assertEqual(datetime.fromisoformat(body["refresh_expires_at"]), created + timedelta(days=90))

    def test_an_unknown_refresh_token_revokes_nothing(self):
        response = self._refresh("never-issued", self._enrol())
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "refresh_invalid"))

    def test_withdrawn_grant_revokes_the_session_at_refresh(self):
        _device, tokens = self._session(email="device.teammate@test.local")
        db.session.execute(sa.update(VaUserAccessGrants).where(
            VaUserAccessGrants.user_id == self.teammate.user_id
        ).values(grant_status=VaStatuses.deactive))
        db.session.commit()
        response = self._refresh(tokens["refresh_token"])
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "session_revoked"))
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.teammate.user_id))
        self.assertEqual(row.revoked_reason, "grant_withdrawn")

    def test_a_password_or_factor_reset_ends_device_sessions_without_a_wipe(self):
        _device, tokens = self._session(email="device.teammate@test.local")
        self.teammate.bump_session_version()
        db.session.commit()
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(tokens)).status_code, 401)
        response = self._refresh(tokens["refresh_token"])
        # session_ended, not session_revoked: a forgotten-password reset must
        # not make the phone destroy that interviewer's unsent interviews.
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "session_ended"))
        self.assertEqual(self._refresh(tokens["refresh_token"]).get_json()["code"], "session_ended")
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.teammate.user_id))
        self.assertEqual(row.revoked_reason, "account_changed")

    def test_sign_out_ends_the_session(self):
        _device, tokens = self._session()
        self.assertEqual(self.client.delete(f"{API}/sessions/current", headers=self._bearer(tokens)).status_code, 204)
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(tokens)).status_code, 401)
        self.assertEqual(self._refresh(tokens["refresh_token"]).get_json()["code"], "session_revoked")

    # ── bearer scope ───────────────────────────────────────────────────────

    def test_bearer_token_is_not_accepted_outside_the_api(self):
        _device, tokens = self._session()
        # Present first: the token does open /api/v1.
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(tokens)).status_code, 200)
        self.assertEqual(self.client.get("/intake/", headers=self._bearer(tokens)).status_code, 302)

    def test_a_cookie_session_has_no_device_session_to_end(self):
        self._login(str(self.interviewer.user_id))
        self.assertEqual(self.client.get(f"{INTAKE}/cases").status_code, 200)
        self.assertEqual(self.client.get(ME_ACCESS).status_code, 200)
        response = self.client.delete(f"{API}/sessions/current")
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "unauthorized"))

    def test_signed_out_and_empty_bearer_are_unauthorized(self):
        response = self.client.get(ME_ACCESS)
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "unauthorized"))
        self.assertEqual(self._upload({"access_token": ""}).status_code, 401)

    def test_removed_device_and_client_paths_are_gone(self):
        _device, tokens = self._session()
        bearer = self._bearer(tokens)
        # Present first: the replacements answer.
        self.assertEqual(self.client.get(ME_ACCESS, headers=bearer).status_code, 200)
        self.assertEqual(self.client.post("/api/v1/me/terms", json={}, headers=bearer).status_code, 400)
        for method, path in (
            ("get", "/api/v1/device/bootstrap"), ("get", "/api/v1/device/units"),
            ("post", "/api/v1/device/terms"), ("post", "/api/v1/device/sessions"),
            ("post", "/api/v1/device/enroll"), ("get", "/api/v1/device/instruments/X/translations/en"),
            ("get", "/api/v1/client/bootstrap"),
        ):
            self.assertEqual(getattr(self.client, method)(path, headers=bearer).status_code, 404, path)

    def test_device_responses_set_no_cookie(self):
        device = self._enrol()
        signed_in = self._sign_in(device)
        self.assertEqual(signed_in.status_code, 201, signed_in.get_json())
        tokens = signed_in.get_json()
        responses = [
            self.client.get(ME_ACCESS, headers=self._bearer(tokens)),
            self._refresh(tokens["refresh_token"], device=device),
            signed_in,
        ]
        responses.append(self._upload(responses[1].get_json()))
        for response in responses:
            self.assertIn(response.status_code, (200, 201))
            self.assertNotIn("Set-Cookie", response.headers)

    # ── access in the sign-in reply ────────────────────────────────────────

    # server_time in the access body is the instant of each response.
    @mock.patch("app.services.project_clock._now", return_value=datetime(2026, 11, 6, 6, 0, tzinfo=UTC))
    def test_sign_in_and_refresh_carry_the_me_access_body(self, _now):
        device, tokens = self._session()
        access = self.client.get(ME_ACCESS, headers=self._bearer(tokens)).get_json()
        self.assertEqual(access["user"]["user_id"], str(self.interviewer.user_id))
        self.assertEqual(tokens["access"], access)
        self.assertEqual(self._bootstrap(self._bearer(tokens))["user"], access["user"])
        refreshed = self._refresh(tokens["refresh_token"])
        self.assertEqual(refreshed.status_code, 200)
        self.assertEqual(refreshed.get_json()["access"], access)

    # server_time in the access body is the instant of each response.
    @mock.patch("app.services.project_clock._now", return_value=datetime(2026, 11, 6, 6, 0, tzinfo=UTC))
    def test_me_access_sets_the_csrf_header_for_a_cookie_and_never_a_bearer(self, _now):
        _device, tokens = self._session()
        bearer = self.client.get(ME_ACCESS, headers=self._bearer(tokens))
        self.assertEqual(bearer.status_code, 200)
        self.assertNotIn("X-CSRFToken", bearer.headers)
        self.assertNotIn("Set-Cookie", bearer.headers)
        self._login(str(self.interviewer.user_id))
        cookie = self.client.get(ME_ACCESS)
        self.assertEqual(cookie.status_code, 200)
        self.assertTrue(cookie.headers["X-CSRFToken"])
        self.assertEqual(cookie.get_json(), bearer.get_json())

    def test_pending_terms_still_get_access_in_the_reply(self):
        user = self._get_or_make_user("device.terms@test.local", PASSWORD)
        self._grant(user, self.PROJECT_ID)
        user.pw_reset_t_and_c = False
        db.session.commit()
        device = self._enrol()
        response = self._sign_in(device, email="device.terms@test.local")
        self.assertEqual(response.status_code, 201, response.get_json())
        body = response.get_json()
        self.assertTrue(body["terms_required"])
        self.assertEqual([p["project_id"] for p in body["access"]["projects"]], [self.PROJECT_ID])

    # server_time in the access body is the instant of each response.
    @mock.patch("app.services.project_clock._now", return_value=datetime(2026, 11, 6, 6, 0, tzinfo=UTC))
    def test_native_session_refresh_and_me_access_are_credential_scoped(self, _now):
        """A mixed account receives only the roles a device can exercise."""
        user, _ = self._worker(
            "device.native.mixed.summary@test.local", VaAccessRoles.coder)
        db.session.add_all([
            VaUserAccessGrants(
                user_id=user.user_id, role=VaAccessRoles.admin,
                scope_type=VaAccessScopeTypes.global_scope,
                notes="native boundary test", grant_status=VaStatuses.active,
            ),
            VaUserAccessGrants(
                user_id=user.user_id, role=VaAccessRoles.data_manager,
                scope_type=VaAccessScopeTypes.project, project_id=self.OTHER_PROJECT_ID,
                notes="native boundary test", grant_status=VaStatuses.active,
            ),
        ])
        db.session.commit()

        _device, tokens = self._session(email=user.email)
        native = tokens["access"]
        refreshed = self._refresh(tokens["refresh_token"])
        self.assertEqual(refreshed.status_code, 200, refreshed.get_json())
        refreshed_access = refreshed.get_json()["access"]
        refreshed_tokens = refreshed.get_json()
        bearer_access_response = self.client.get(ME_ACCESS, headers=self._bearer(refreshed_tokens))
        self.assertEqual(bearer_access_response.status_code, 200)
        self.assertEqual(native, refreshed_access)
        self.assertEqual(native, bearer_access_response.get_json())
        self.assertEqual(native["roles"], [VaAccessRoles.coder.value])
        self.assertFalse(native["is_admin"])
        self.assertFalse(native["account"]["privileged"])
        self.assertTrue(native["account"]["pii_visible"])
        self.assertEqual(native["admin_actions"], [])
        self.assertEqual([p["project_id"] for p in native["projects"]], [self.PROJECT_ID])
        self.assertEqual(native["demo_coding"], {"available": False, "project_ids": []})

        # The browser credential remains capable of using the account's full
        # grants after native responses have been built.
        self._login(str(user.user_id))
        cookie = self.client.get(ME_ACCESS)
        self.assertEqual(cookie.status_code, 200)
        browser = cookie.get_json()
        self.assertTrue(browser["is_admin"])
        self.assertTrue(browser["account"]["privileged"])
        self.assertIn(self.OTHER_PROJECT_ID, [p["project_id"] for p in browser["projects"]])
        self.assertNotEqual(browser, native)

    def test_admin_interviewer_has_no_native_demo_coding_grant(self):
        user, _ = self._worker(
            "device.native.admin.interviewer@test.local", VaAccessRoles.interviewer)
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=VaAccessRoles.admin,
            scope_type=VaAccessScopeTypes.global_scope,
            notes="native demo boundary test", grant_status=VaStatuses.active,
        ))
        project = db.session.get(VaProjectMaster, self.PROJECT_ID)
        project.demo_training_enabled = True
        db.session.commit()

        _device, tokens = self._session(email=user.email)
        access = tokens["access"]
        self.assertFalse(access["is_admin"])
        self.assertEqual(access["demo_coding"], {"available": False, "project_ids": []})
        self.assertNotIn(self.PROJECT_ID, access["demo_coding"]["project_ids"])

    def test_native_bearer_refuses_privileged_and_browser_only_api_surfaces(self):
        user, _ = self._worker(
            "device.native.surface.boundary@test.local", VaAccessRoles.coder)
        db.session.add_all([
            VaUserAccessGrants(
                user_id=user.user_id, role=VaAccessRoles.admin,
                scope_type=VaAccessScopeTypes.global_scope,
                notes="native surface boundary test", grant_status=VaStatuses.active,
            ),
            VaUserAccessGrants(
                user_id=user.user_id, role=VaAccessRoles.data_manager,
                scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT_ID,
                notes="native surface boundary test", grant_status=VaStatuses.active,
            ),
        ])
        db.session.commit()
        _device, tokens = self._session(email=user.email)
        bearer = self._bearer(tokens)

        for path in (
            "/api/v1/data-management/submissions",
            "/api/v1/analytics/kpi",
        ):
            with self.subTest(path=path):
                response = self.client.get(path, headers=bearer)
                self.assertEqual(response.status_code, 403, response.get_json())

        for method, path in (
            ("get", "/api/v1/translations/NOPE"),
            ("get", "/api/v1/projects/NOPE/people-roles"),
            ("get", "/api/v1/projects/NOPE/people-roles.csv"),
            ("get", "/api/v1/area/projects"),
            ("get", "/api/v1/area/staff?project=NOPE"),
            ("get", "/api/v1/area/summary?project=NOPE"),
            ("post", "/api/v1/profile/password/generate"),
            ("post", "/api/v1/profile/passkeys/options"),
        ):
            with self.subTest(path=path):
                response = getattr(self.client, method)(path, json={} if method == "post" else None, headers=bearer)
                self.assertEqual(response.status_code, 403, response.get_json())
                self.assertEqual(response.get_json()["code"], "cookie_session_required")

    def test_native_coder_scope_is_positive_only_for_its_project(self):
        user, _ = self._worker(
            "device.native.coder.scope@test.local", VaAccessRoles.coder)
        _device, tokens = self._session(email=user.email)
        headers = self._bearer(tokens)
        projects = self.client.get("/api/v1/coding/projects", headers=headers)
        self.assertEqual(projects.status_code, 200, projects.get_json())
        self.assertIn(self.PROJECT_ID, projects.get_json()["projects"])
        self.assertNotIn(self.OTHER_PROJECT_ID, projects.get_json()["projects"])
        inside = self.client.get(
            "/api/v1/coding/available", query_string={"project_id": self.PROJECT_ID}, headers=headers)
        outside = self.client.get(
            "/api/v1/coding/available", query_string={"project_id": self.OTHER_PROJECT_ID}, headers=headers)
        self.assertEqual(inside.status_code, 200, inside.get_json())
        self.assertEqual(outside.status_code, 200, outside.get_json())
        self.assertEqual(outside.get_json()["count"], 0)

    def test_native_mixed_interviewer_dm_cannot_supervise_but_cookie_dm_can(self):
        user, _ = self._worker(
            "device.native.interviewer.dm@test.local", VaAccessRoles.interviewer)
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=VaAccessRoles.data_manager,
            scope_type=VaAccessScopeTypes.project, project_id=self.OTHER_PROJECT_ID,
            notes="native supervision boundary test", grant_status=VaStatuses.active,
        ))
        db.session.commit()
        other = self._web_case(project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        inside = self._web_case()
        _device, tokens = self._session(email=user.email)
        headers = self._bearer(tokens)

        outside_update = self.client.patch(
            f"{INTAKE}/deaths/{other.death_id}",
            json={"deceased_name": "Should Stay Hidden"}, headers=headers)
        self.assertEqual(outside_update.status_code, 404, outside_update.get_json())

        flagged = self.client.post(
            f"{INTAKE}/cases/{inside.death_id}/flags",
            json={"kind": "cancel", "reason": "native boundary test"}, headers=headers)
        self.assertEqual(flagged.status_code, 200, flagged.get_json())
        self.assertEqual(flagged.get_json()["case"]["pending_flag"], "cancel")
        self.assertEqual(db.session.get(VaDeathRegister, inside.death_id).status, "registered")

        self._login(str(user.user_id))
        cookie_update = self.client.patch(
            f"{INTAKE}/deaths/{other.death_id}",
            json={"deceased_name": "Cookie DM Update"}, headers=self._csrf_headers())
        self.assertEqual(cookie_update.status_code, 200, cookie_update.get_json())
        self.assertEqual(cookie_update.get_json()["case"]["deceased_name"], "Cookie DM Update")

    # ── submissions ────────────────────────────────────────────────────────

    def test_upload_is_idempotent_on_client_draft_id(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id)
        self.assertEqual(first.status_code, 201, first.get_json())
        body = first.get_json()
        self.assertTrue(body["va_sid"])
        self.assertEqual(body["outcome"], "completed")
        self.assertEqual(body["case"]["status"], "submitted")
        self.assertFalse(body["superseded"])

        again = self._upload(tokens, client_draft_id)
        self.assertEqual(again.status_code, 200)
        self.assertEqual(again.get_json(), body)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.client_draft_id == client_draft_id)), 1)
        version = db.session.scalar(sa.select(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == body["va_sid"]))
        self.assertEqual(version.payload_data["intake_source"], "device")

    def test_an_older_served_form_version_is_flagged_for_qa_never_refused(self):
        from app.services import served_form_service
        _device, tokens = self._session()
        current = served_form_service.composed_version()
        older = current.split("-")[0] + "-0000000000"
        for sent, outdated in ((current, False), (older, True), ("2023072701", False)):
            with self.subTest(version=sent):
                draft = {"schemaVersion": 1, "formVersion": "2022", "instrumentId": "va_who_2022",
                         "instrumentVersion": sent, "data": _complete_answers()}
                response = self._upload(tokens, draft=draft)
                self.assertEqual(response.status_code, 201, response.get_json())
                version = db.session.scalar(sa.select(VaSubmissionPayloadVersion).where(
                    VaSubmissionPayloadVersion.va_sid == response.get_json()["va_sid"]))
                self.assertEqual(version.payload_data["FormVersion"], sent)
                self.assertIs(version.payload_data["form_version_outdated"], outdated)

    def _drafts_of(self, client_draft_id):
        return db.session.scalars(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.client_draft_id == client_draft_id)).all()

    def test_resend_with_the_same_hash_is_200_and_echoes_it(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id)
        self.assertEqual(first.status_code, 201, first.get_json())
        digest = hashlib.sha256(json.dumps(_complete_answers(), separators=(",", ":")).encode()).hexdigest()
        self.assertEqual(first.get_json()["answers_sha256"], digest)
        # An upper-case hash is the same hash.
        again = self._upload(tokens, client_draft_id, answers_sha256=digest.upper())
        self.assertEqual((again.status_code, again.get_json()), (200, first.get_json()))
        self.assertEqual(len(self._drafts_of(client_draft_id)), 1)

    # ── last completed version wins (digitva-xpqm) ──────────────────────────

    @staticmethod
    def _times(ago=timedelta(0)):
        """Device times: completed *ago* before the device clock read, which is now."""
        now = datetime.now(UTC)
        return {"completedAt": (now - ago).isoformat(), "deviceClockAt": now.isoformat()}

    def _history(self, death_id):
        return db.session.scalars(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == uuid.UUID(death_id), VaWebIntakeDraft.status == "replaced")).all()

    @staticmethod
    def _hash(answers):
        return hashlib.sha256(json.dumps(answers, separators=(",", ":")).encode()).hexdigest()

    def test_upload_reply_says_whose_answers_the_coder_has(self):
        _device, tokens = self._session()
        body = self._upload(tokens).get_json()
        self.assertEqual(
            (body["kept"], body["locked"], body["received_sha256"]), ("incoming", False, body["answers_sha256"]))
        self.assertEqual(body["received_sha256"], self._hash(_complete_answers()))

    def test_resend_with_newer_other_answers_becomes_the_coder_version(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id, draft={"data": _complete_answers(), **self._times()}).get_json()
        changed = {**_complete_answers(), "Id10017": "Changed"}
        other = self._upload(tokens, client_draft_id, draft={"data": changed})
        body = other.get_json()
        self.assertEqual(other.status_code, 200, body)
        self.assertNotEqual(body["answers_sha256"], first["answers_sha256"])
        self.assertEqual(
            (body["kept"], body["locked"], body["received_sha256"], body["va_sid"]),
            ("incoming", False, self._hash(changed), first["va_sid"]),
        )
        self.assertEqual(body["answers_sha256"], self._hash(changed))
        drafts = self._drafts_of(client_draft_id)
        self.assertEqual((len(drafts), drafts[0].answers_sha256), (1, self._hash(changed)))
        versions = db.session.scalars(sa.select(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == first["va_sid"])).all()
        self.assertEqual(sorted(v.revision_reason_code or "" for v in versions), ["", "resubmitted"])
        # The earlier version is history, and the coder's payload is the new one.
        history = self._history(first["case"]["death_id"])
        self.assertEqual([h.answers_sha256 for h in history], [first["answers_sha256"]])
        self.assertEqual(
            db.session.get(VaSubmissions, first["va_sid"]).active_payload_version_id,
            next(v.payload_version_id for v in versions if v.revision_reason_code == "resubmitted"))
        # The same resend again is the same result, nothing more stored.
        again = self._upload(tokens, client_draft_id, draft={"data": changed})
        self.assertEqual((again.status_code, again.get_json()), (200, body))
        self.assertEqual(len(self._history(first["case"]["death_id"])), 1)

    def test_resend_with_older_other_answers_is_kept_as_history_once(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id).get_json()
        older = {**_complete_answers(), "Id10017": "Older"}
        other = self._upload(tokens, client_draft_id, draft={"data": older, **self._times(timedelta(hours=1))})
        body = other.get_json()
        self.assertEqual(other.status_code, 200, body)
        self.assertEqual(
            (body["kept"], body["locked"], body["received_sha256"], body["answers_sha256"]),
            ("server", False, self._hash(older), first["answers_sha256"]),
        )
        self.assertEqual(len(self._drafts_of(client_draft_id)), 1)
        self.assertEqual(self._drafts_of(client_draft_id)[0].answers_sha256, first["answers_sha256"])
        history = self._history(first["case"]["death_id"])
        self.assertEqual([h.answers_sha256 for h in history], [self._hash(older)])
        self.assertEqual(history[0].sections[0].data["Id10017"], "Older")
        # A retry stores no second history row.
        retry = self._upload(tokens, client_draft_id, draft={"data": older, **self._times(timedelta(hours=1))})
        self.assertEqual(retry.get_json()["kept"], "server")
        self.assertEqual(len(self._history(first["case"]["death_id"])), 1)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == first["va_sid"])), 1)

    def test_a_resend_after_coding_finished_is_history_and_locked(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id).get_json()
        set_submission_workflow_state(first["va_sid"], WORKFLOW_CODER_FINALIZED, reason="test", by_role="test")
        db.session.commit()
        changed = {**_complete_answers(), "Id10017": "Late"}
        other = self._upload(tokens, client_draft_id, draft={"data": changed})
        body = other.get_json()
        self.assertEqual(other.status_code, 200, body)
        self.assertEqual(
            (body["kept"], body["locked"], body["received_sha256"], body["answers_sha256"]),
            ("server", True, self._hash(changed), first["answers_sha256"]),
        )
        self.assertEqual([h.answers_sha256 for h in self._history(first["case"]["death_id"])], [self._hash(changed)])
        self.assertEqual(get_submission_workflow_state(first["va_sid"]), WORKFLOW_CODER_FINALIZED)
        # An identical resend stays a no-op.
        same = self._upload(tokens, client_draft_id)
        self.assertEqual((same.status_code, same.get_json()["kept"], same.get_json()["locked"]), (200, "incoming", False))

    def test_concurrent_resend_compares_the_hash_too(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id).get_json()
        real_find = intake_svc.find_device_upload
        # The first lookup misses (the other request has not committed yet),
        # so the insert hits the unique index and the retry finds the winner.
        lookups = []

        def find_late(user, draft_id):
            lookups.append(draft_id)
            return None if len(lookups) == 1 else real_find(user, draft_id)

        with mock.patch.object(intake_svc, "find_device_upload", side_effect=find_late):
            same = self._upload(tokens, client_draft_id)
        self.assertEqual((same.status_code, same.get_json()), (200, first))
        lookups.clear()
        with mock.patch.object(intake_svc, "find_device_upload", side_effect=find_late):
            other = self._upload(tokens, client_draft_id, draft={"data": {**_complete_answers(), "Id10017": "Changed"}})
        self.assertEqual((other.status_code, other.get_json()["kept"]), (200, "incoming"))
        self.assertEqual(len(self._drafts_of(client_draft_id)), 1)

    def test_a_second_upload_of_an_interview_the_caller_submitted_is_a_correction(self):
        _device, tokens = self._session()
        first = self._upload(tokens).get_json()
        death_id = first["case"]["death_id"]
        submissions = db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissions))
        changed = {**_complete_answers(), "Id10017": "Again"}
        second_id = uuid.uuid4()
        second = self._upload(tokens, second_id, death_id=death_id, draft={"data": changed})
        body = second.get_json()
        self.assertEqual(second.status_code, 201, body)
        self.assertEqual(
            (body["va_sid"], body["superseded"], body["kept"], body["locked"], body["received_sha256"]),
            (first["va_sid"], False, "incoming", False, self._hash(changed)),
        )
        self.assertEqual(body["answers_sha256"], self._hash(changed))
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissions)), submissions)
        self.assertFalse(db.session.scalars(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == uuid.UUID(death_id), VaWebIntakeDraft.status == "superseded")).all())
        # Its retry is the same correction, not another.
        again = self._upload(tokens, second_id, death_id=death_id, draft={"data": changed})
        self.assertEqual((again.status_code, again.get_json()["kept"]), (201, "incoming"))
        self.assertEqual(len(self._history(death_id)), 1)

    def test_a_phone_completion_beats_newer_unfinished_browser_saves_and_they_become_history(self):
        _device, tokens = self._session()
        death = self._web_case()
        draft = intake_svc.start_draft(
            self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=death.death_id)
        intake_svc.save_draft_sections(draft, sections={"consented": {"Id10017": "Browser unfinished"}})
        db.session.commit()
        response = self._upload(
            tokens, death_id=str(death.death_id), draft={"data": _complete_answers(), **self._times(timedelta(hours=1))})
        body = response.get_json()
        self.assertEqual(response.status_code, 201, body)
        self.assertEqual((body["kept"], body["locked"], body["case"]["status"]), ("incoming", False, "submitted"))
        db.session.expire_all()
        submitted = db.session.get(VaWebIntakeDraft, draft.draft_id)
        self.assertEqual((submitted.status, submitted.va_sid), ("submitted", body["va_sid"]))
        history = self._history(str(death.death_id))
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].sections[0].data, {"Id10017": "Browser unfinished"})

    def test_a_phone_completion_after_older_browser_saves_keeps_no_history(self):
        _device, tokens = self._session()
        death = self._web_case()
        draft = intake_svc.start_draft(
            self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=death.death_id)
        intake_svc.save_draft_sections(draft, sections={"consented": {"Id10017": "Browser"}})
        draft.updated_at = datetime.now(UTC) - timedelta(hours=2)
        db.session.commit()
        response = self._upload(tokens, death_id=str(death.death_id), draft={"data": _complete_answers(), **self._times()})
        self.assertEqual((response.status_code, response.get_json()["kept"]), (201, "incoming"))
        self.assertEqual(self._history(str(death.death_id)), [])

    def test_a_correction_never_notifies_the_case_again(self):
        _device, tokens = self._session()
        death = self._web_case()
        intake_svc.start_draft(self.teammate, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=death.death_id)
        db.session.commit()
        client_draft_id = uuid.uuid4()
        self.assertEqual(self._upload(tokens, client_draft_id, death_id=str(death.death_id)).status_code, 201)

        def sent():
            return db.session.scalar(sa.select(sa.func.count()).select_from(MapUserNotification).where(
                MapUserNotification.kind == "case_submitted_by_other", MapUserNotification.death_id == death.death_id))

        self.assertEqual(sent(), 1)
        for answers in ({**_complete_answers(), "Id10017": "A"}, {**_complete_answers(), "Id10017": "B"}):
            self.assertEqual(self._upload(tokens, client_draft_id, draft={"data": answers}).get_json()["kept"], "incoming")
            self.assertEqual(self._upload(tokens, death_id=str(death.death_id), draft={"data": answers}).status_code, 201)
        self.assertEqual(sent(), 1)

    def test_a_newer_completed_resend_that_is_partial_moves_the_case_out_of_coding(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id).get_json()
        partial = {"Id10013": "yes", "Id10017": "Bina", "interview_outcome": "partially_completed"}
        response = self._upload(
            tokens, client_draft_id, draft={"data": partial}, completion={"valid": False, "issues": []})
        body = response.get_json()
        self.assertEqual((response.status_code, body["kept"], body["outcome"]), (200, "incoming", "partially_completed"))
        self.assertEqual(body["case"]["status"], "paused")
        self.assertEqual(get_submission_workflow_state(first["va_sid"]), WORKFLOW_CONSENT_REFUSED)
        self.assertIsNone(db.session.get(VaDeathRegister, uuid.UUID(first["case"]["death_id"])).va_sid)

    def test_upload_with_a_wrong_hash_or_bad_answers_stores_nothing(self):
        _device, tokens = self._session()
        text = json.dumps(_complete_answers(), separators=(",", ":"))
        wrong = hashlib.sha256(b"other").hexdigest()
        cases = (
            ({"answers_sha256": wrong}, "answers_hash_invalid"),
            ({"answers_sha256": "z" * 64}, "answers_hash_required"),
            ({"answers_sha256": wrong[:63]}, "answers_hash_required"),
            ({"answers_sha256": None}, "answers_hash_required"),
            ({"answers_json": None}, "answers_hash_required"),
            ({"answers_json": {"Id10017": "x"}}, "answers_hash_required"),
            ({"answers_json": text, "answers_sha256": hashlib.sha256(text.encode()).hexdigest()[:63] + "G"},
             "answers_hash_required"),
        )
        for fields, code in cases:
            with self.subTest(fields=fields):
                response = self._upload(tokens, **fields)
                self.assertEqual((response.status_code, response.get_json()["code"]), (422, code))
        for raw in ('["a"]', '"text"', "not json", "null"):
            with self.subTest(raw=raw):
                response = self._upload(tokens, answers_json=raw)
                self.assertEqual((response.status_code, response.get_json()["code"]), (422, "invalid_interview"))
        # The old shape (answers only in draft.data) is no longer an upload.
        old = self.client.post(f"{INTAKE}/submissions", headers=self._bearer(tokens), json={
            "client_draft_id": str(uuid.uuid4()), "site_id": self.SITE_ID, "project_id": self.PROJECT_ID,
            "draft": {"data": _complete_answers()}, "completion": {"valid": True, "issues": []}})
        self.assertEqual((old.status_code, old.get_json()["code"]), (422, "answers_hash_required"))
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id)), 0)

    def test_upload_without_a_valid_completion_needs_an_incomplete_outcome(self):
        _device, tokens = self._session()
        response = self._upload(tokens, completion={"valid": False, "issues": []})
        self.assertEqual((response.status_code, response.get_json()["code"]), (422, "invalid_interview"))

    def test_another_interviewers_client_draft_id_is_not_theirs_to_read(self):
        _device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        self.assertEqual(self._upload(tokens, client_draft_id).status_code, 201)
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        response = self._upload(teammate_tokens, client_draft_id)
        self.assertEqual(response.status_code, 409)
        self.assertNotIn("va_sid", response.get_json())

    def test_upload_outside_scope_is_refused(self):
        _device, tokens = self._session()
        # A site of another project: the device's project has no such site.
        other_site = self._upload(tokens, site_id=self.OTHER_SITE_ID)
        self.assertEqual(other_site.status_code, 403)
        unknown_case = self._upload(tokens, death_id=str(uuid.uuid4()))
        self.assertEqual(unknown_case.status_code, 404)
        # A case in another project the interviewer can reach on the web.
        other = intake_svc.register_death(
            self.interviewer, project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID,
            deceased_name="Other Case", deceased_sex="female",
            date_of_death=(date.today() - timedelta(days=3)).isoformat(), age_years=60,
        )
        db.session.commit()
        cross = self._upload(tokens, death_id=str(other.death_id), site_id=self.OTHER_SITE_ID)
        self.assertEqual(cross.status_code, 404)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id)), 0)

    def test_upload_for_a_case_a_teammate_submitted_is_kept_as_a_superseded_copy(self):
        _device, teammate_tokens = self._session(email="device.teammate@test.local")
        won = self._upload(teammate_tokens).get_json()
        death_id = won["case"]["death_id"]
        submissions_before = db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissions))

        _device2, tokens = self._session()
        answers = {**_complete_answers(), "Id10017": "Different"}
        late = self._upload(tokens, death_id=death_id, draft={"data": answers})
        self.assertEqual(late.status_code, 201, late.get_json())
        body = late.get_json()
        self.assertTrue(body["superseded"])
        self.assertIsNone(body["va_sid"])
        self.assertEqual(body["case"], {"death_id": death_id, "unique_id": won["case"]["unique_id"], "status": "submitted",
                                        "phone_alias": None})
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissions)), submissions_before)
        copy = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id, VaWebIntakeDraft.death_id == uuid.UUID(death_id)))
        self.assertEqual(copy.status, "superseded")
        self.assertEqual(copy.sections[0].data["Id10017"], "Different")
        self.assertEqual(copy.answers_sha256, body["answers_sha256"])
        self.assertEqual(copy.answers_sha256, hashlib.sha256(
            json.dumps(answers, separators=(",", ":")).encode()).hexdigest())
        # Its resend: the same hash is 200; other answers are kept as history, locked.
        client_draft_id = copy.client_draft_id
        self.assertEqual(self._upload(tokens, client_draft_id, death_id=death_id, draft={"data": answers}).status_code, 200)
        changed = self._upload(tokens, client_draft_id, death_id=death_id, draft={"data": {**answers, "Id10017": "Z"}})
        self.assertEqual(
            (changed.status_code, changed.get_json()["kept"], changed.get_json()["locked"]), (200, "server", True))
        self.assertEqual(len(self._history(death_id)), 1)
        # The winning case's identity is untouched by the copy.
        self.assertEqual(db.session.get(VaDeathRegister, uuid.UUID(death_id)).deceased_name, "Bina Sahu")

    # ── offline cases (digitva-kmk.4) ───────────────────────────────────────

    def _web_case(self, user=None, project_id=None, site_id=None, **fields):
        death = intake_svc.register_death(
            user or self.interviewer, project_id=project_id or self.PROJECT_ID, site_id=site_id or self.SITE_ID,
            deceased_name=fields.pop("deceased_name", "Kamla Devi"), deceased_sex="female",
            date_of_death=(date.today() - timedelta(days=4)).isoformat(), age_years=64, **fields,
        )
        db.session.commit()
        return death

    def _register(self, tokens, client_death_id=None, **fields):
        body = {
            "client_death_id": str(client_death_id or uuid.uuid4()), "site_id": self.SITE_ID,
            "project_id": self.PROJECT_ID,
            "deceased_name": "Ram Lal Verma", "deceased_sex": "male",
            "date_of_death": (date.today() - timedelta(days=2)).isoformat(), "age_years": "58",
            "informant_name": "Sita Verma", "informant_phone": "+91 98765-43210",
            **fields,
        }
        return self.client.post(f"{INTAKE}/deaths", json=body, headers=self._bearer(tokens))

    def _cases(self, tokens, **params):
        params.setdefault("project_id", self.PROJECT_ID)
        response = self.client.get(f"{INTAKE}/cases", query_string=params, headers=self._bearer(tokens))
        self.assertEqual(response.status_code, 200, response.get_json())
        return response

    def _attempt(self, tokens, death_id, client_attempt_id=None, **body):
        return self.client.post(f"{INTAKE}/cases/{death_id}/attempts", json={
            "client_attempt_id": str(client_attempt_id or uuid.uuid4()), "outcome": "no_answer", **body,
        }, headers=self._bearer(tokens))

    #: The states an app downloads for offline visits (its choice, by ``state=``).
    ACTIVE = "registered,scheduled,not_reachable,paused,refused,in_progress"

    def test_cases_is_the_browser_worklist_of_one_project(self):
        _device, tokens = self._session()
        waiting = self._web_case(informant_phone="9876543210", informant_name="Mohan Das")
        refused = self._web_case(deceased_name="Refused Case")
        intake_svc.log_contact_attempt(self.interviewer, refused.death_id, outcome="refused")
        theirs = self._web_case(user=self.teammate, deceased_name="Teammate Started")
        intake_svc.start_draft(self.teammate, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=theirs.death_id)
        submitted = self._web_case(deceased_name="Submitted Case")
        other_project = self._web_case(project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        db.session.commit()
        self.assertEqual(self._upload(tokens, death_id=str(submitted.death_id)).status_code, 201)

        response = self._cases(tokens)
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        body = response.get_json()
        self.assertEqual(set(body), {"cases", "counts", "next_cursor"})
        rows = {row["death_id"]: row for row in body["cases"]}
        # Every state in scope, the teammate's in-progress case included,
        # and only the named project.
        for death in (waiting, refused, theirs, submitted):
            self.assertIn(str(death.death_id), rows)
        self.assertNotIn(str(other_project.death_id), rows)
        self.assertEqual(body["counts"]["submitted"], 1)

        row = rows[str(waiting.death_id)]
        self.assertEqual(row["state"], "registered")
        self.assertIs(row["has_informant_phone"], True)
        self.assertNotIn("informant_phone_masked", row)
        self.assertIn("possible_duplicates", row)
        self.assertNotIn("prefill", row)
        self.assertNotIn("9876543210", response.get_data(as_text=True))

        # The app's active download is the same list with state=.
        active = {row["death_id"] for row in self._cases(tokens, state=self.ACTIVE).get_json()["cases"]}
        self.assertIn(str(waiting.death_id), active)
        self.assertIn(str(theirs.death_id), active)
        self.assertNotIn(str(submitted.death_id), active)
        mine = {row["death_id"] for row in self._cases(tokens, mine="true").get_json()["cases"]}
        self.assertIn(str(waiting.death_id), mine)
        self.assertNotIn(str(theirs.death_id), mine)

    def test_bearer_and_cookie_lists_return_identical_rows(self):
        _device, tokens = self._session()
        self._web_case(informant_phone="9876543210", deceased_name="Same Row")
        self._web_case(deceased_name="Same Row")  # a possible duplicate of the first
        self._web_case(project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        for params in ({}, {"state": "registered"}, {"mine": "true"}):
            device = self._cases(tokens, **params).get_json()
            self._login(str(self.interviewer.user_id))
            browser = self.client.get("/api/v1/intake/cases", query_string=params)
            self.client.delete_cookie("session")
            self.assertEqual(browser.headers["Cache-Control"], "no-store")
            browser_rows = [r for r in browser.get_json()["cases"] if r["project_id"] == self.PROJECT_ID]
            self.assertTrue(device["cases"], params)
            self.assertEqual(json.dumps(device["cases"], sort_keys=True),
                             json.dumps(browser_rows, sort_keys=True), params)
        self.assertTrue(any(row["possible_duplicates"] for row in device["cases"]))

    def test_project_id_is_required(self):
        _device, tokens = self._session()
        refusals = [
            self._register(tokens, project_id=None),
            self._upload(tokens, project_id=""),
        ]
        for response in refusals:
            self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"),
                             response.request.path)
        # Present: the same calls answer.
        self.assertEqual(self._cases(tokens, project_id=self.PROJECT_ID).status_code, 200)

    def test_cases_page_with_a_cursor_and_refuse_a_bad_limit(self):
        _device, tokens = self._session()
        first, second = self._web_case(deceased_name="Page One"), self._web_case(deceased_name="Page Two")
        seen, cursor = [], None
        while True:
            body = self._cases(tokens, limit=1, **({"cursor": cursor} if cursor else {})).get_json()
            self.assertLessEqual(len(body["cases"]), 1)
            seen += [row["death_id"] for row in body["cases"]]
            cursor = body["next_cursor"]
            if not cursor:
                break
        self.assertIn(str(first.death_id), seen)
        self.assertIn(str(second.death_id), seen)
        self.assertEqual(len(seen), len(set(seen)))
        bad = self.client.get(f"{INTAKE}/cases?limit=x&project_id={self.PROJECT_ID}", headers=self._bearer(tokens))
        self.assertEqual((bad.status_code, bad.get_json()["code"]), (400, "invalid_request"))
        self.assertEqual(self.client.get(f"{INTAKE}/cases").status_code, 401)

    def test_offline_registration_is_idempotent_on_client_death_id(self):
        _device, tokens = self._session()
        client_death_id = uuid.uuid4()
        created = self._register(tokens, client_death_id)
        self.assertEqual(created.status_code, 201, created.get_json())
        case = created.get_json()["case"]
        self.assertEqual(case["state"], "registered")
        # The reply is the case's detail body, as GET /cases/<id>.
        detail = self._detail(tokens, case["death_id"]).get_json()["case"]
        self.assertEqual(case, detail)
        self.assertEqual(case["informant"]["phone"], "9876543210")
        self.assertEqual(case["prefill"]["deceased"]["givenNames"], "Ram Lal")
        death = db.session.get(VaDeathRegister, uuid.UUID(case["death_id"]))
        self.assertEqual((death.client_death_id, death.informant_phone), (client_death_id, "9876543210"))

        again = self._register(tokens, client_death_id, deceased_name="Changed On Resend")
        self.assertEqual(again.status_code, 200)
        self.assertEqual(again.get_json()["case"]["death_id"], case["death_id"])
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister).where(
            VaDeathRegister.client_death_id == client_death_id)), 1)
        self.assertEqual(db.session.get(VaDeathRegister, uuid.UUID(case["death_id"])).deceased_name, "Ram Lal Verma")

        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        taken = self._register(teammate_tokens, client_death_id)
        self.assertEqual((taken.status_code, taken.get_json()["code"]), (409, "conflict"))
        self.assertNotIn("case", taken.get_json())

    def test_offline_registration_refusals(self):
        _device, tokens = self._session()
        before = db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister))
        for fields, expected in (
            ({"informant_phone": "12345"}, (422, "invalid_registration")),
            ({"deceased_name": ""}, (422, "invalid_registration")),
            ({"date_of_death": "2999-01-01"}, (422, "invalid_registration")),
            ({"deceased_name": ["x"]}, (422, "invalid_registration")),
            ({"client_death_id": "not-a-uuid"}, (400, "invalid_request")),
            ({"site_id": ""}, (400, "invalid_request")),
            ({"site_id": self.OTHER_SITE_ID}, (403, "forbidden")),
        ):
            response = self._register(tokens, **fields)
            self.assertEqual((response.status_code, response.get_json()["code"]), expected, fields)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister)), before)

    def test_a_death_registered_offline_then_interviewed_offline_uploads_in_order(self):
        _device, tokens = self._session()
        client_death_id = uuid.uuid4()
        case = self._register(tokens, client_death_id).get_json()["case"]
        uploaded = self._upload(tokens, death_id=case["death_id"])
        self.assertEqual(uploaded.status_code, 201, uploaded.get_json())
        body = uploaded.get_json()
        self.assertEqual(body["case"]["death_id"], case["death_id"])
        self.assertEqual(body["case"]["status"], "submitted")
        self.assertIsNotNone(body["va_sid"])
        # A late resend of the registration still answers with the same case.
        again = self._register(tokens, client_death_id)
        self.assertEqual((again.status_code, again.get_json()["case"]["state"]), (200, "submitted"))
        # And the case leaves the active download.
        active = self._cases(tokens, state=self.ACTIVE).get_json()["cases"]
        self.assertNotIn(case["death_id"], [row["death_id"] for row in active])

    def test_offline_attempt_is_idempotent_on_client_attempt_id(self):
        from app.models import MapCaseContactAttempt

        _device, tokens = self._session()
        death = self._web_case()
        client_attempt_id = uuid.uuid4()
        logged = self._attempt(tokens, death.death_id, client_attempt_id)
        self.assertEqual(logged.status_code, 201, logged.get_json())
        self.assertEqual(logged.get_json()["case"]["state"], "not_reachable")
        resent = self._attempt(tokens, death.death_id, client_attempt_id)
        self.assertEqual(resent.status_code, 200)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(MapCaseContactAttempt).where(
            MapCaseContactAttempt.client_attempt_id == client_attempt_id)), 1)
        # The case has since moved on: a resend still acknowledges, logs nothing.
        intake_svc.start_draft(self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=death.death_id)
        db.session.commit()
        self.assertEqual(self._attempt(tokens, death.death_id, client_attempt_id).status_code, 200)
        self.assertEqual(self._attempt(tokens, death.death_id).status_code, 409)
        # The same id on another case, or by another interviewer, is a conflict.
        other = self._web_case(deceased_name="Other Case")
        self.assertEqual(self._attempt(tokens, other.death_id, client_attempt_id).status_code, 409)
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        self.assertEqual(self._attempt(teammate_tokens, death.death_id, client_attempt_id).status_code, 409)

    def test_offline_attempt_and_visit_refusals(self):
        _device, tokens = self._session()
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        death = self._web_case()
        # A project the teammate holds no grant in, an unknown and a malformed id.
        other_project = self._web_case(project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        for death_id in (other_project.death_id, uuid.uuid4(), "not-a-uuid"):
            self.assertEqual(self._attempt(teammate_tokens, death_id).status_code, 404, death_id)
            visit = self.client.post(f"{INTAKE}/cases/{death_id}/visit", json={"next_visit_at": None},
                                     headers=self._bearer(teammate_tokens))
            self.assertEqual(visit.status_code, 404, death_id)
        bad = self._attempt(tokens, death.death_id, outcome="gossip")
        self.assertEqual((bad.status_code, bad.get_json()["code"]), (422, "invalid_attempt"))
        self.assertEqual(self._attempt(tokens, death.death_id, client_attempt_id="x").status_code, 400)
        late = self.client.post(f"{INTAKE}/cases/{death.death_id}/visit", json={"next_visit_at": "2020-01-01T09:00:00+00:00"},
                                headers=self._bearer(tokens))
        self.assertEqual((late.status_code, late.get_json()["code"]), (422, "invalid_visit"))

    def test_offline_visit_schedules_the_case_and_a_resend_sets_the_same_date(self):
        _device, tokens = self._session()
        death = self._web_case()
        when = (datetime.now(UTC) + timedelta(days=2)).replace(microsecond=0).isoformat()
        for _ in range(2):
            response = self.client.post(f"{INTAKE}/cases/{death.death_id}/visit", json={"next_visit_at": when},
                                        headers=self._bearer(tokens))
            self.assertEqual(response.status_code, 200, response.get_json())
            self.assertEqual(response.get_json()["case"]["state"], "scheduled")
            self.assertEqual(response.get_json()["case"]["next_visit_at"], when)

    def test_outstanding_report_records_pending_registrations(self):
        _device, tokens = self._session()
        pending = str(uuid.uuid4())
        response = self.client.post(f"{INTAKE}/outstanding", json={
            "count": 0, "unique_ids": [], "client_draft_ids": [], "client_death_ids": [pending.upper()],
        }, headers=self._bearer(tokens))
        self.assertEqual(response.status_code, 200)
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(row.outstanding_client_death_ids, [pending])
        bad = self.client.post(f"{INTAKE}/outstanding", json={"count": 0, "client_death_ids": ["x"]},
                               headers=self._bearer(tokens))
        self.assertEqual(bad.status_code, 400)

    # ── size limits ────────────────────────────────────────────────────────

    def test_oversized_bodies_are_refused_with_413(self):
        device, tokens = self._session()
        big = "x" * (17 * 1024)
        report = "x" * (257 * 1024)
        for response in (
            self._sign_in(device, password=big),
            self.client.post(f"{API}/enroll", json={"code": big}),
            self._refresh(tokens["refresh_token"], note=report),
            self.client.post(f"{INTAKE}/outstanding", json={"count": 0, "note": report}, headers=self._bearer(tokens)),
        ):
            self.assertEqual((response.status_code, response.get_json()["code"]), (413, "payload_too_large"))
        # The upload gets 2 MB: 17 KB is fine there, 2 MB + 1 is not.
        ok = self._upload(tokens, draft={"data": {**_complete_answers(), "Id10476": big}})
        self.assertEqual(ok.status_code, 201, ok.get_json())
        huge = self._upload(tokens, draft={"data": {"Id10476": "x" * (2 * 1024 * 1024)}})
        self.assertEqual((huge.status_code, huge.get_json()["code"]), (413, "payload_too_large"))

    def test_deeply_nested_or_huge_answers_are_refused_before_storing(self):
        _device, tokens = self._session()
        nested = "leaf"
        for _ in range(intake_svc.DEVICE_ANSWERS_MAX_DEPTH):
            nested = {"n": nested}
        deep = self._upload(tokens, draft={"data": {**_complete_answers(), "Id10476": nested}})
        self.assertEqual((deep.status_code, deep.get_json()["code"]), (422, "invalid_interview"))
        with mock.patch.object(intake_svc, "DEVICE_ANSWERS_MAX_BYTES", 200):
            large = self._upload(tokens, draft={"data": {**_complete_answers(), "Id10476": "x" * 300}})
        self.assertEqual((large.status_code, large.get_json()["code"]), (422, "invalid_interview"))
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id)), 0)

    # ── interview times and clock skew (digitva-latk) ─────────────────────

    _DRAFT = {"schemaVersion": 1, "formVersion": "2022", "id": "local-1", "instrumentId": "va_who_2022",
              "instrumentVersion": "2023072701", "createdAt": "2026-09-30T08:00:00+00:00",
              "updatedAt": "2026-09-30T09:00:00+00:00"}

    def _timed_upload(self, tokens, answers=None, **envelope):
        draft = {**self._DRAFT, "data": answers or _complete_answers(), **envelope}
        return self._upload(tokens, draft=draft)

    def _payload_and_draft(self, response):
        va_sid = response.get_json()["va_sid"]
        version = db.session.scalar(sa.select(VaSubmissionPayloadVersion).where(VaSubmissionPayloadVersion.va_sid == va_sid))
        draft = db.session.scalar(sa.select(VaWebIntakeDraft).where(VaWebIntakeDraft.va_sid == va_sid))
        return version, draft

    def test_upload_times_become_payload_start_and_end_and_server_time_stays_submission_date(self):
        _device, tokens = self._session()
        started, completed = "2026-10-01T10:00:00+05:30", "2026-10-01T10:45:00+05:30"
        before = datetime.now(UTC)
        response = self._timed_upload(tokens, startedAt=started, completedAt=completed)
        self.assertEqual(response.status_code, 201, response.get_json())
        version, draft = self._payload_and_draft(response)
        payload = version.payload_data
        self.assertEqual((payload["start"], payload["end"], payload["today"]), (started, completed, "2026-10-01"))
        self.assertGreaterEqual(datetime.fromisoformat(payload["SubmissionDate"]), before)
        self.assertEqual((draft.meta["startedAt"], draft.meta["completedAt"]), (started, completed))
        self.assertNotIn("clockSkewSeconds", draft.meta)

    def test_upload_without_times_keeps_the_old_payload_times(self):
        _device, tokens = self._session()
        response = self._timed_upload(tokens)
        version, draft = self._payload_and_draft(response)
        payload = version.payload_data
        self.assertEqual(payload["start"], self._DRAFT["createdAt"])
        self.assertEqual(payload["end"], payload["SubmissionDate"])
        self.assertNotIn("completedAt", draft.meta)
        self.assertNotIn("clockSkewSeconds", draft.meta)

    def test_device_clock_behind_the_server_is_stored_as_positive_skew_and_changes_no_time(self):
        _device, tokens = self._session()
        behind = (datetime.now(UTC) - timedelta(seconds=90)).astimezone(timezone(timedelta(hours=5, minutes=30)))
        completed = "2026-10-01T10:45:00+05:30"
        response = self._timed_upload(tokens, completedAt=completed, deviceClockAt=behind.isoformat())
        self.assertEqual(response.status_code, 201, response.get_json())
        version, draft = self._payload_and_draft(response)
        self.assertAlmostEqual(draft.meta["clockSkewSeconds"], 90, delta=15)
        self.assertEqual(version.payload_data["end"], completed)

    def test_device_clock_ahead_of_the_server_is_negative_skew(self):
        _device, tokens = self._session()
        ahead = datetime.now(UTC) + timedelta(seconds=600)
        response = self._timed_upload(tokens, deviceClockAt=ahead.isoformat())
        _version, draft = self._payload_and_draft(response)
        self.assertAlmostEqual(draft.meta["clockSkewSeconds"], -600, delta=15)

    def test_clock_offset_is_stored_exposed_and_flagged_past_four_hours(self):
        _device, tokens = self._session()
        small = self._timed_upload(tokens, clockOffsetSeconds=-120)
        self.assertEqual(small.status_code, 201, small.get_json())
        version, draft = self._payload_and_draft(small)
        self.assertEqual(draft.meta["clockOffsetSeconds"], -120)
        self.assertEqual(version.payload_data["device_clock_offset_seconds"], -120)
        self.assertNotIn("clockSuspect", draft.meta)
        self.assertNotIn("device_clock_suspect", version.payload_data)
        _device2, tokens2 = self._session(email="device.teammate@test.local")
        big = self._timed_upload(tokens2, clockOffsetSeconds=5 * 3600)
        self.assertEqual(big.status_code, 201, big.get_json())
        version, draft = self._payload_and_draft(big)
        self.assertTrue(draft.meta["clockSuspect"])
        self.assertEqual(version.payload_data["device_clock_offset_seconds"], 5 * 3600)
        self.assertTrue(version.payload_data["device_clock_suspect"])

    def test_clock_offset_is_clamped_and_must_be_an_integer(self):
        _device, tokens = self._session()
        for bad in ("60", 1.5, True):
            response = self._timed_upload(tokens, clockOffsetSeconds=bad)
            self.assertEqual((response.status_code, response.get_json()["code"]), (422, "invalid_interview"), bad)
        huge = self._timed_upload(tokens, clockOffsetSeconds=10 ** 12)
        self.assertEqual(huge.status_code, 201, huge.get_json())
        self.assertEqual(self._payload_and_draft(huge)[1].meta["clockOffsetSeconds"], intake_svc._MAX_CLOCK_OFFSET_SECONDS)

    def test_completion_in_the_server_future_is_flagged_but_kept(self):
        _device, tokens = self._session()
        future = (datetime.now(UTC) + timedelta(hours=1)).isoformat()
        response = self._timed_upload(tokens, completedAt=future)
        self.assertEqual(response.status_code, 201, response.get_json())
        version, draft = self._payload_and_draft(response)
        self.assertTrue(draft.meta["clockSuspect"])
        self.assertTrue(version.payload_data["device_clock_suspect"])
        near = (datetime.now(UTC) + timedelta(minutes=2)).isoformat()
        _device2, tokens2 = self._session(email="device.teammate@test.local")
        ok = self._timed_upload(tokens2, completedAt=near)
        self.assertNotIn("clockSuspect", self._payload_and_draft(ok)[1].meta)

    def test_device_api_responses_carry_a_date_header(self):
        _device, tokens = self._session()
        response = self._timed_upload(tokens)
        self.assertTrue(response.headers.get("Date"))

    def test_superseded_copy_keeps_the_times_and_skew(self):
        _device, teammate_tokens = self._session(email="device.teammate@test.local")
        death_id = self._upload(teammate_tokens).get_json()["case"]["death_id"]
        _device2, tokens = self._session()
        clock = (datetime.now(UTC) - timedelta(seconds=90)).isoformat()
        late = self._upload(tokens, death_id=death_id, draft={**self._DRAFT, "data": _complete_answers(),
                            "startedAt": "2026-10-01T10:00:00Z", "completedAt": "2026-10-01T10:45:00Z", "deviceClockAt": clock})
        self.assertTrue(late.get_json()["superseded"])
        copy = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id, VaWebIntakeDraft.death_id == uuid.UUID(death_id)))
        self.assertEqual((copy.meta["startedAt"], copy.meta["completedAt"]), ("2026-10-01T10:00:00Z", "2026-10-01T10:45:00Z"))
        self.assertAlmostEqual(copy.meta["clockSkewSeconds"], 90, delta=15)

    def test_malformed_or_offsetless_times_are_refused_before_storing(self):
        _device, tokens = self._session()
        for field in ("startedAt", "completedAt", "deviceClockAt"):
            for bad in ("yesterday", "2026-10-01T10:45:00", "2026-10-01", 1759315500, None):
                with self.subTest(field=field, bad=bad):
                    response = self._timed_upload(tokens, **{field: bad})
                    self.assertEqual((response.status_code, response.get_json()["code"]), (422, "invalid_interview"))
                    self.assertIn(field, response.get_json()["error"])
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id)), 0)

    def test_recheck_evaluates_today_at_the_device_completion_time_not_now(self):
        _device, tokens = self._session()
        completed = datetime.now(UTC).astimezone(timezone(timedelta(hours=-3))) - timedelta(days=3)
        with mock.patch.object(intake_svc, "derive_validation_errors", wraps=intake_svc.derive_validation_errors) as derive, \
                mock.patch.object(intake_svc, "strip_irrelevant_answers", wraps=intake_svc.strip_irrelevant_answers) as strip:
            response = self._timed_upload(
                tokens, answers={**_complete_answers(), "Id10023": completed.date().isoformat()},
                completedAt=completed.isoformat())
        self.assertEqual(response.status_code, 201, response.get_json())
        for call in (derive, strip):
            self.assertEqual(call.call_args.kwargs["now"], completed)
            self.assertEqual(call.call_args.kwargs["now"].utcoffset(), timedelta(hours=-3))
        version, _draft = self._payload_and_draft(response)
        self.assertEqual(version.payload_data["today"], completed.date().isoformat())

    def test_superseded_path_is_bounded_too(self):
        _device, teammate_tokens = self._session(email="device.teammate@test.local")
        death_id = self._upload(teammate_tokens).get_json()["case"]["death_id"]
        _device2, tokens = self._session()
        nested = "leaf"
        for _ in range(intake_svc.DEVICE_ANSWERS_MAX_DEPTH):
            nested = [nested]
        late = self._upload(tokens, death_id=death_id, draft={"data": {**_complete_answers(), "Id10476": nested}})
        self.assertEqual(late.status_code, 422)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id)), 0)

    # ── locked prefill and partial birth dates (digitva-p6fs.9, tld2) ──────

    _TAMPERED = {
        "Id10010": "Someone Else", "Id10010b": "male",
        "Id10010c": "00000000-0000-0000-0000-000000000000", "Id10002": "veryl",
        "abha_number": "99999999999999",
    }

    def _locked_case(self):
        """A case at a unit with an HIV preset and ABHA, interviewed by a
        profile that locks name and sex; returns (case, authoritative)."""
        from app.services import organization_service as org

        self.interviewer.name = "Device Worker"
        self.interviewer.sex = "male"
        self.interviewer.year_of_birth = date.today().year - 35
        d1, _p1, _d2 = self._tree()
        org.set_unit_va_presets(self.PROJECT_ID, d1.org_unit_id, hiv_mortality="high", malaria_mortality=None)
        death = self._web_case(org_unit_id=str(d1.org_unit_id), abha_number="12345678901234")
        return death, {
            "Id10010": "Device Worker", "Id10010b": "male",
            "Id10010c": str(self.interviewer.user_id), "Id10002": "high", "abha_number": "12345678901234",
        }

    def test_upload_overwrites_tampered_locked_answers(self):
        death, authoritative = self._locked_case()
        _device, tokens = self._session()
        response = self._upload(tokens, death_id=str(death.death_id),
                                draft={"data": {**_complete_answers(), **self._TAMPERED}})
        self.assertEqual(response.status_code, 201, response.get_json())
        payload = db.session.scalar(sa.select(VaSubmissionPayloadVersion.payload_data).where(
            VaSubmissionPayloadVersion.va_sid == response.get_json()["va_sid"]))
        draft = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == death.death_id, VaWebIntakeDraft.user_id == self.interviewer.user_id))
        for name, value in authoritative.items():
            with self.subTest(name=name):
                self.assertEqual(payload[name], value)
                self.assertEqual(draft.sections[0].data[name], value)
        self.assertEqual(payload["Id10017"], "Bina")

    def test_untampered_upload_is_unaffected(self):
        death, authoritative = self._locked_case()
        _device, tokens = self._session()
        response = self._upload(tokens, death_id=str(death.death_id),
                                draft={"data": {**_complete_answers(), **authoritative}})
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertEqual(response.get_json()["outcome"], "completed")
        draft = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == death.death_id, VaWebIntakeDraft.user_id == self.interviewer.user_id))
        self.assertEqual(draft.sections[0].data, {**_complete_answers(), **authoritative})

    def test_superseded_copy_overwrites_tampered_locked_answers(self):
        death, authoritative = self._locked_case()
        _device, teammate_tokens = self._session(email="device.teammate@test.local")
        self.assertEqual(self._upload(teammate_tokens, death_id=str(death.death_id)).status_code, 201)
        _device2, tokens = self._session()
        late = self._upload(tokens, death_id=str(death.death_id),
                            draft={"data": {**_complete_answers(), **self._TAMPERED}})
        self.assertTrue(late.get_json()["superseded"])
        copy = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.user_id == self.interviewer.user_id, VaWebIntakeDraft.death_id == death.death_id))
        for name, value in authoritative.items():
            with self.subTest(name=name):
                self.assertEqual(copy.sections[0].data[name], value)

    def test_offline_registration_takes_a_partial_birth_date(self):
        _device, tokens = self._session()
        created = self._register(tokens, date_of_birth_partial="1966-04")
        self.assertEqual(created.status_code, 201, created.get_json())
        case = created.get_json()["case"]
        self.assertEqual(db.session.get(VaDeathRegister, uuid.UUID(case["death_id"])).date_of_birth_partial, "1966-04")
        answers = case["prefill"]["answers"]
        self.assertEqual((answers["Id10020"], answers["dob_precision"], answers["dob_month_year"]),
                         ("no", "month_year", "1966-04-01"))
        for fields in ({"date_of_birth_partial": "1966-13"},
                       {"date_of_birth_partial": "1966", "date_of_birth": "1966-04-02"}):
            refused = self._register(tokens, **fields)
            self.assertEqual((refused.status_code, refused.get_json()["code"]), (422, "invalid_registration"), fields)

    # ── units and translations ─────────────────────────────────────────────

    def _tree(self):
        """District D1 with PHC P1 below it, and district D2, in the device project."""
        units = self._org(self.PROJECT_ID, "D1", "D1.P1", "D2")
        return units["D1"], units["P1"], units["D2"]

    def _org(self, project_id, *paths):
        """A district/PHC tree in *project_id* with one unit per ltree path;
        ``{unit_code: unit}``."""
        from app.models.mas_organization import MasOrgLevel, MasOrgUnit

        levels = {
            depth: MasOrgLevel(project_id=project_id, level_code=code, level_name=code.title(), depth=depth)
            for depth, code in ((1, "district"), (2, "phc"))
        }
        db.session.add_all(levels.values())
        db.session.flush()
        units = {}
        for path in paths:
            *parents, code = path.split(".")
            row = MasOrgUnit(org_unit_id=uuid.uuid4(), project_id=project_id,
                             org_level_id=levels[len(parents) + 1].org_level_id,
                             parent_org_unit_id=units[parents[-1]].org_unit_id if parents else None,
                             unit_code=code, unit_name=f"Unit {code}", path=path, is_active=True)
            db.session.add(row)
            db.session.flush()
            units[code] = row
        db.session.commit()
        return units

    def test_units_are_the_interviewers_reachable_units(self):
        d1, p1, d2 = self._tree()
        unit_user = self._get_or_make_user("device.unit@test.local", PASSWORD)
        db.session.add(VaUserAccessGrants(
            user_id=unit_user.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=d1.org_unit_id, notes="device unit grant", grant_status=VaStatuses.active,
        ))
        # A coder grant elsewhere must not widen the interviewer picker.
        db.session.add(VaUserAccessGrants(
            user_id=unit_user.user_id, role=VaAccessRoles.coder, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=d2.org_unit_id, notes="device unit coder grant", grant_status=VaStatuses.active,
        ))
        db.session.commit()

        _device, tokens = self._session(email="device.unit@test.local")
        body = self._units(self.PROJECT_ID, self._bearer(tokens)).get_json()
        self.assertTrue(body["scoped"])
        self.assertEqual(body["project_id"], self.PROJECT_ID)
        self.assertEqual({u["unit_code"] for u in body["units"]}, {"D1", "P1"})
        self.assertEqual({lvl["level_code"] for lvl in body["levels"]}, {"district", "phc"})

        _device2, project_tokens = self._session()
        whole = self._units(self.PROJECT_ID, self._bearer(project_tokens)).get_json()
        self.assertFalse(whole["scoped"])
        self.assertEqual({u["unit_code"] for u in whole["units"]}, {"D1", "P1", "D2"})
        self.assertTrue(all(u["selectable"] for u in whole["units"]))

    def test_units_need_a_credential_and_a_cookie_gets_the_same_tree(self):
        _device, tokens = self._session()
        bearer = self._units(self.PROJECT_ID, self._bearer(tokens))
        self.assertEqual(bearer.status_code, 200)
        self._login(str(self.interviewer.user_id))
        self.assertEqual(self._units(self.PROJECT_ID, {}).get_json(), bearer.get_json())
        signed_out = _FreshGClient(self.app, self.app.response_class, use_cookies=True)
        self.assertEqual(signed_out.get(f"/api/v1/organization/{self.PROJECT_ID}/units").status_code, 401)

    def test_translations_only_for_the_projects_instrument_and_locales(self):
        from app.models.mas_instrument_locales import LIFECYCLE_APPROVED, MasInstrumentLocales
        from app.routes.api.organization import served_instrument_locales

        project = db.session.get(VaProjectMaster, self.PROJECT_ID)
        code, _ = served_instrument_locales(project)
        for locale, name in (("hi", "Hindi"), ("ta", "Tamil")):
            if db.session.get(MasInstrumentLocales, (code, locale)) is None:
                db.session.add(MasInstrumentLocales(
                    instrument_code=code, locale_code=locale, language_name=name, version=3, is_active=True,
                    updated_at=datetime.now(UTC), lifecycle_state=LIFECYCLE_APPROVED))
        project.web_intake_available_locales = None
        db.session.commit()
        _device, tokens = self._session()

        def get(locale, instrument=code):
            return self.client.get(f"/api/v1/instruments/{instrument}/translations/{locale}",
                                   query_string={"project_id": self.PROJECT_ID}, headers=self._bearer(tokens))

        # Every instrument locale is served while the project names none...
        self.assertEqual(get("ta").status_code, 200)
        hi = get("hi")
        self.assertEqual(hi.status_code, 200)
        self.assertEqual(hi.get_json()["version"], 3)
        self.assertTrue(hi.headers["ETag"])
        self.assertEqual(get("en").status_code, 200)
        # ...then only the ones it names.
        project.web_intake_available_locales = ["hi"]
        db.session.commit()
        self.assertEqual(get("hi").status_code, 200)
        refused = get("ta")
        self.assertEqual((refused.status_code, refused.get_json()["code"]), (404, "not_found"))
        self.assertEqual(get("hi", instrument="PHMRC_ADULT").status_code, 404)
        self.assertEqual(get("xx").status_code, 404)

    # ── case detail, multi-project (digitva-p6fs.24) ───────────────────────

    def _detail(self, tokens, death_id):
        return self.client.get(f"{INTAKE}/cases/{death_id}", headers=self._bearer(tokens))

    def _contact_case(self, **fields):
        return self._web_case(
            informant_name="Mohan Das", informant_phone="9876543210", informant_phone_2="9123456780",
            address="Near the temple", address_house_street="House 12", address_village_ward="Ward 4",
            address_landmark="Water tank", remarks="Call after noon", abha_number="12345678901234",
            father_name="Hari Das", mother_name="Gita Das", **fields,
        )

    def test_case_detail_has_full_contacts_and_no_abha_or_parents(self):
        _device, tokens = self._session()
        death = self._contact_case()
        response = self._detail(tokens, death.death_id)
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        case = response.get_json()["case"]
        self.assertEqual(case["informant"], {"name": "Mohan Das", "phone": "9876543210", "phone_2": "9123456780"})
        self.assertEqual(case["household_address"], {
            "address": "Near the temple", "house_street": "House 12", "village_ward": "Ward 4", "landmark": "Water tank",
            "latitude": None, "longitude": None, "accuracy_m": None, "captured_at": None,
        })
        self.assertEqual(case["remarks"], "Call after noon")
        self.assertEqual(case["deceased"]["name"], "Kamla Devi")
        self.assertEqual(case["state"], "registered")
        self.assertTrue(case["registered_by_me"])
        self.assertEqual(case["prefill"]["answers"]["Id10007"], "Mohan Das")
        self.assertEqual(case["links"]["self"], f"{INTAKE}/cases/{death.death_id}")
        self.assertEqual(case["links"]["attempts"], f"{INTAKE}/cases/{death.death_id}/attempts")
        # The detail's own fields carry no ABHA, parents or other ids. (The
        # prefill keeps what it already carried.)
        detail_only = {k: v for k, v in case.items() if k != "prefill"}
        text = json.dumps(detail_only)
        self.assertIn("Mohan Das", text)
        for absent in ("12345678901234", "Hari Das", "Gita Das", "abha", "father", "mother", "client_",
                       "registered_by\"", "started_by_user_id", "duplicate_of"):
            self.assertNotIn(absent, text)

    def test_case_detail_scope_is_the_worklist_scope(self):
        _device, tokens = self._session()
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        other_project = self._web_case(project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        # A second authorized project: found, no project_id needed.
        self.assertEqual(self._detail(tokens, other_project.death_id).status_code, 200)
        # A project the teammate has no grant in: 404.
        self.assertEqual(self._detail(teammate_tokens, other_project.death_id).status_code, 404)
        for death_id in (uuid.uuid4(), "not-a-uuid"):
            self.assertEqual(self._detail(tokens, death_id).status_code, 404)
        # "Details pending" is its starter's only.
        draft = intake_svc.start_draft(self.teammate, project_id=self.PROJECT_ID, site_id=self.SITE_ID)
        db.session.commit()
        self.assertEqual(db.session.get(VaDeathRegister, draft.death_id).status, "draft_identity")
        self.assertEqual(self._detail(teammate_tokens, draft.death_id).status_code, 200)
        self.assertEqual(self._detail(tokens, draft.death_id).status_code, 404)
        # Any state in scope: a submitted case still opens.
        submitted = self._web_case(deceased_name="Done Case")
        self.assertEqual(self._upload(tokens, death_id=str(submitted.death_id)).status_code, 201)
        detail = self._detail(tokens, submitted.death_id)
        self.assertEqual((detail.status_code, detail.get_json()["case"]["state"]), (200, "submitted"))

    def test_case_detail_for_a_unit_grant_is_its_subtree_only(self):
        no_unit = self._web_case(deceased_name="No Unit")  # before the tree exists
        d1, p1, d2 = self._tree()
        inside = self._web_case(deceased_name="Inside Case", org_unit_id=str(p1.org_unit_id))
        outside = self._web_case(deceased_name="Outside Case", org_unit_id=str(d2.org_unit_id))
        unit_user = self._get_or_make_user("device.unit.detail@test.local", PASSWORD)
        db.session.add(VaUserAccessGrants(
            user_id=unit_user.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=d1.org_unit_id, notes="device unit grant", grant_status=VaStatuses.active,
        ))
        db.session.commit()
        _device, tokens = self._session(email="device.unit.detail@test.local")
        self.assertEqual(self._detail(tokens, inside.death_id).status_code, 200)
        self.assertEqual(self._detail(tokens, outside.death_id).status_code, 404)
        self.assertEqual(self._detail(tokens, no_unit.death_id).status_code, 404)

    def test_browser_case_detail_is_scoped_and_not_stored(self):
        other_project = self._web_case(project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        mine = self._contact_case()
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{mine.death_id}").status_code, 401)
        self._login(str(self.teammate.user_id))
        response = self.client.get(f"/api/v1/intake/cases/{mine.death_id}")
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        self.assertEqual(response.get_json()["case"]["informant"]["phone"], "9876543210")
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{other_project.death_id}").status_code, 404)

    def test_bearer_and_cookie_detail_bodies_match(self):
        _device, tokens = self._session()
        death = self._contact_case()
        draft = intake_svc.start_draft(self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID,
                                       death_id=death.death_id)
        db.session.commit()
        device = self._detail(tokens, death.death_id).get_json()["case"]
        self._login(str(self.interviewer.user_id))
        browser = self.client.get(f"/api/v1/intake/cases/{death.death_id}").get_json()["case"]
        self.assertEqual(device["my_draft_id"], str(draft.draft_id))
        self.assertIn("prefill", device)
        self.assertEqual(set(browser["links"]), {"self", "attempts", "visit", "start_interview", "form"})
        self.assertEqual(device, browser)

    def test_bootstrap_lists_every_authorized_project(self):
        _device, tokens = self._session()
        body = self._bootstrap(self._bearer(tokens))
        projects = {p["project_id"]: p for p in body["projects"]}
        self.assertEqual(set(projects), {self.PROJECT_ID, self.OTHER_PROJECT_ID})
        other = projects[self.OTHER_PROJECT_ID]
        self.assertEqual(other["project_name"], f"Device {self.OTHER_PROJECT_ID}")
        self.assertEqual(other["form_options"]["web_intake_mode"], "both")
        self.assertEqual([s["site_id"] for s in other["sites"]], [self.OTHER_SITE_ID])
        self.assertEqual(other["form_options"]["project_id"], self.OTHER_PROJECT_ID)
        for key in ("config_version", "enabled_extensions", "translation_versions"):
            self.assertIn(key, other["form_options"])
        policy = other["prefill_policy"]
        self.assertEqual(policy["direct"], intake_svc._prefill_from_death(None, self.interviewer))
        self.assertEqual(policy["answer_fields"]["Id10007"], "informant_name")
        self.assertEqual(policy["locked_fields"], ["abha_number", "abha_address"])
        self.assertEqual(policy["units"], {})
        # The teammate (enrolment project only) gets one project.
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        teammate = self._bootstrap(self._bearer(teammate_tokens))
        self.assertEqual([p["project_id"] for p in teammate["projects"]], [self.PROJECT_ID])

    def test_prefill_policy_units_match_a_direct_start(self):
        d1, p1, d2 = self._tree()
        policy = intake_svc.prefill_policy(self.interviewer, self.PROJECT_ID)
        self.assertEqual(set(policy["units"]), {str(d1.org_unit_id), str(p1.org_unit_id), str(d2.org_unit_id)})
        draft = intake_svc.start_draft(self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID,
                                       org_unit_id=str(p1.org_unit_id))
        self.assertEqual(policy["units"][str(p1.org_unit_id)]["answers"], draft.prefill["answers"])
        self.assertEqual(draft.prefill["answers"]["Id10055"], "P1 Unit P1")

    def test_project_id_selects_another_authorized_project(self):
        _device, tokens = self._session()
        home = self._web_case(deceased_name="Home Case")
        away = self._web_case(deceased_name="Away Case", project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        first = [row["death_id"] for row in self._cases(tokens, project_id=self.PROJECT_ID).get_json()["cases"]]
        self.assertIn(str(home.death_id), first)
        self.assertNotIn(str(away.death_id), first)
        second = [row["death_id"] for row in self._cases(tokens, project_id=self.OTHER_PROJECT_ID).get_json()["cases"]]
        self.assertEqual(second, [str(away.death_id)])
        units = self._units(self.OTHER_PROJECT_ID, self._bearer(tokens))
        self.assertEqual((units.status_code, units.get_json()["project_id"]), (200, self.OTHER_PROJECT_ID))
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        # ``project_id`` is an optional filter on the case list: without it, every
        # project of the interviewer's.
        unfiltered = {row["death_id"] for row in self.client.get(f"{INTAKE}/cases", headers=self._bearer(tokens)).get_json()["cases"]}
        self.assertLessEqual({str(home.death_id), str(away.death_id)}, unfiltered)
        for project_id in (self.OTHER_PROJECT_ID, "NOPE99"):
            refused = self.client.get(f"{INTAKE}/cases", query_string={"project_id": project_id},
                                      headers=self._bearer(teammate_tokens))
            self.assertEqual((refused.status_code, refused.get_json()["code"]), (403, "project_forbidden"), project_id)
        self.assertEqual(self._units(self.OTHER_PROJECT_ID, self._bearer(teammate_tokens)).status_code, 403)

    def test_mutations_hold_to_the_named_project(self):
        _device, tokens = self._session()
        home = self._web_case(deceased_name="Home Case")
        away = self._web_case(deceased_name="Away Case", project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        # A site of the first project registered into the second.
        mixed = self._register(tokens, project_id=self.OTHER_PROJECT_ID, site_id=self.SITE_ID)
        self.assertEqual((mixed.status_code, mixed.get_json()["code"]), (403, "forbidden"))
        # An interview naming a case of another project than project_id.
        wrong = self._upload(tokens, project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID,
                             death_id=str(home.death_id))
        self.assertEqual(wrong.status_code, 404)
        # Attempts and visits are keyed by the case: any authorized project's
        # case, no project_id; a project without a grant is 404.
        self.assertEqual(self._attempt(tokens, away.death_id).status_code, 201)
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        self.assertEqual(self._attempt(teammate_tokens, away.death_id).status_code, 404)
        visit = self.client.post(f"{INTAKE}/cases/{away.death_id}/visit", json={"next_visit_at": None},
                                 headers=self._bearer(teammate_tokens))
        self.assertEqual(visit.status_code, 404)
        # A named project the teammate holds no grant in.
        named = self._register(teammate_tokens, project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        self.assertEqual((named.status_code, named.get_json()["code"]), (403, "project_forbidden"))

    def test_registration_then_interview_sync_in_a_second_project(self):
        _device, tokens = self._session()
        client_death_id, client_draft_id = uuid.uuid4(), uuid.uuid4()
        registered = self._register(tokens, client_death_id, project_id=self.OTHER_PROJECT_ID,
                                    site_id=self.OTHER_SITE_ID)
        self.assertEqual(registered.status_code, 201, registered.get_json())
        case = registered.get_json()["case"]
        self.assertEqual(case["project_id"], self.OTHER_PROJECT_ID)
        uploaded = self._upload(tokens, client_draft_id, project_id=self.OTHER_PROJECT_ID,
                                site_id=self.OTHER_SITE_ID, death_id=case["death_id"])
        self.assertEqual(uploaded.status_code, 201, uploaded.get_json())
        self.assertEqual(uploaded.get_json()["case"]["status"], "submitted")
        again = self._register(tokens, client_death_id, project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID)
        self.assertEqual((again.status_code, again.get_json()["case"]["death_id"]), (200, case["death_id"]))
        resent = self._upload(tokens, client_draft_id, project_id=self.OTHER_PROJECT_ID,
                              site_id=self.OTHER_SITE_ID, death_id=case["death_id"])
        self.assertEqual(resent.status_code, 200)
        self.assertEqual(resent.get_json()["va_sid"], uploaded.get_json()["va_sid"])

    def _withdraw(self, project_id):
        db.session.execute(sa.update(VaUserAccessGrants).where(
            VaUserAccessGrants.user_id == self.interviewer.user_id,
            VaUserAccessGrants.project_id == project_id,
        ).values(grant_status=VaStatuses.deactive))
        db.session.commit()

    def test_session_lasts_while_any_project_grant_remains(self):
        from app.routes.api.organization import served_instrument_locales

        device, tokens = self._session()
        # The enrolment project's grant goes: the device carries on in the other.
        self._withdraw(self.PROJECT_ID)
        response = self._refresh(tokens["refresh_token"])
        self.assertEqual(response.status_code, 200, response.get_json())
        signed_in = self._sign_in(device)
        self.assertEqual(signed_in.status_code, 201, signed_in.get_json())
        tokens = signed_in.get_json()
        bearer = self._bearer(tokens)
        body = self._bootstrap(bearer)
        self.assertEqual([p["project_id"] for p in body["projects"]], [self.OTHER_PROJECT_ID])
        self.assertIsNotNone(body["projects"][0]["form_options"])
        code, _ = served_instrument_locales(db.session.get(VaProjectMaster, self.OTHER_PROJECT_ID))
        path = f"/api/v1/instruments/{code}/translations/en"
        named = self.client.get(path, query_string={"project_id": self.OTHER_PROJECT_ID}, headers=bearer)
        self.assertEqual(named.status_code, 200)
        enrolment = self.client.get(path, query_string={"project_id": self.PROJECT_ID}, headers=bearer)
        self.assertEqual((enrolment.status_code, enrolment.get_json()["code"]), (403, "forbidden"))
        # The last grant goes: revoked, and no new sign-in.
        self._withdraw(self.OTHER_PROJECT_ID)
        gone = self._refresh(tokens["refresh_token"], device=device)
        self.assertEqual((gone.status_code, gone.get_json()["code"]), (401, "session_revoked"))
        refused = self._sign_in(device)
        self.assertEqual((refused.status_code, refused.get_json()["code"]), (403, "no_interviewer_grant"))

    def _set_project_status(self, project_id, status):
        db.session.get(VaProjectMaster, project_id).project_status = status
        db.session.commit()

    def test_closing_the_enrolment_project_does_not_end_the_device(self):
        device, tokens = self._session()
        self.addCleanup(self._set_project_status, self.PROJECT_ID, VaStatuses.active)
        self.addCleanup(self._set_project_status, self.OTHER_PROJECT_ID, VaStatuses.active)
        self._set_project_status(self.PROJECT_ID, VaStatuses.deactive)
        response = self._refresh(tokens["refresh_token"])
        self.assertEqual(response.status_code, 200, response.get_json())
        signed_in = self._sign_in(device)
        self.assertEqual(signed_in.status_code, 201, signed_in.get_json())
        tokens = signed_in.get_json()
        # No active project left: revoked (the app wipes), not kept.
        self._set_project_status(self.OTHER_PROJECT_ID, VaStatuses.deactive)
        gone = self._refresh(tokens["refresh_token"], device=device)
        self.assertEqual((gone.status_code, gone.get_json()["code"]), (401, "session_revoked"))

    # ── owner access rules (digitva-p6fs.24 follow-up) ─────────────────────

    def _unit_grant(self, user, unit):
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=unit.org_unit_id, notes="device unit grant", grant_status=VaStatuses.active,
        ))
        db.session.commit()

    def _ids(self, response):
        self.assertEqual(response.status_code, 200, response.get_json())
        return {row["death_id"] for row in response.get_json()["cases"]}

    def test_grants_on_two_sibling_units_see_both_subtrees_only(self):
        units = self._org(self.PROJECT_ID, "D1", "D1.P1", "D2", "D3")
        in_p1 = self._web_case(deceased_name="In P1", org_unit_id=str(units["P1"].org_unit_id))
        in_d2 = self._web_case(deceased_name="In D2", org_unit_id=str(units["D2"].org_unit_id))
        in_d3 = self._web_case(deceased_name="In D3", org_unit_id=str(units["D3"].org_unit_id))
        # Another worker's "details pending" case inside a granted unit.
        pending = intake_svc.start_draft(self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID,
                                         org_unit_id=str(units["D1"].org_unit_id))
        db.session.commit()
        pending_case = db.session.get(VaDeathRegister, pending.death_id)
        self.assertEqual((pending_case.status, pending_case.org_unit_id), ("draft_identity", units["D1"].org_unit_id))
        worker = self._get_or_make_user("device.two.units@test.local", PASSWORD)
        self._unit_grant(worker, units["D1"])
        self._unit_grant(worker, units["D2"])
        _device, tokens = self._session(email="device.two.units@test.local")

        self._login(str(worker.user_id))
        browser = self._ids(self.client.get("/api/v1/intake/cases"))
        self.client.delete_cookie("session")
        for listed in (self._ids(self._cases(tokens)), browser):
            self.assertIn(str(in_p1.death_id), listed)
            self.assertIn(str(in_d2.death_id), listed)
            self.assertNotIn(str(in_d3.death_id), listed)
            self.assertNotIn(str(pending.death_id), listed)
        self.assertEqual(self._detail(tokens, in_p1.death_id).status_code, 200)
        self.assertEqual(self._detail(tokens, in_d2.death_id).status_code, 200)
        self.assertEqual(self._detail(tokens, in_d3.death_id).status_code, 404)
        self.assertEqual(self._detail(tokens, pending.death_id).status_code, 404)
        body = self._bootstrap(self._bearer(tokens))
        policy = {p["project_id"]: p for p in body["projects"]}[self.PROJECT_ID]["prefill_policy"]
        self.assertEqual(set(policy["units"]), {str(units[c].org_unit_id) for c in ("D1", "P1", "D2")})

        self._login(str(worker.user_id))
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{in_p1.death_id}").status_code, 200)
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{in_d2.death_id}").status_code, 200)
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{in_d3.death_id}").status_code, 404)

    def test_unit_grants_in_two_projects_stay_in_their_own_project(self):
        a = self._org(self.PROJECT_ID, "A1", "A2")
        b = self._org(self.OTHER_PROJECT_ID, "B1", "B2")
        cases = {code: self._web_case(deceased_name=f"Case {code}", org_unit_id=str(unit.org_unit_id))
                 for code, unit in a.items()}
        cases.update({
            code: self._web_case(deceased_name=f"Case {code}", project_id=self.OTHER_PROJECT_ID,
                                 site_id=self.OTHER_SITE_ID, org_unit_id=str(unit.org_unit_id))
            for code, unit in b.items()
        })
        ids = {code: str(death.death_id) for code, death in cases.items()}
        worker = self._get_or_make_user("device.two.projects@test.local", PASSWORD)
        self._unit_grant(worker, a["A1"])
        self._unit_grant(worker, b["B1"])
        _device, tokens = self._session(email="device.two.projects@test.local")

        body = self._bootstrap(self._bearer(tokens))
        projects = {p["project_id"]: p for p in body["projects"]}
        self.assertEqual(set(projects), {self.PROJECT_ID, self.OTHER_PROJECT_ID})
        self.assertEqual(set(projects[self.PROJECT_ID]["prefill_policy"]["units"]), {str(a["A1"].org_unit_id)})
        self.assertEqual(set(projects[self.OTHER_PROJECT_ID]["prefill_policy"]["units"]), {str(b["B1"].org_unit_id)})

        for project_id, code in ((self.PROJECT_ID, "A1"), (self.OTHER_PROJECT_ID, "B1")):
            self.assertEqual(self._ids(self._cases(tokens, project_id=project_id)), {ids[code]})
            units = self._units(project_id, self._bearer(tokens)).get_json()
            self.assertEqual({u["unit_code"] for u in units["units"]}, {code})
        self.assertEqual(self._detail(tokens, ids["B1"]).status_code, 200)
        for code in ("A2", "B2"):
            self.assertEqual(self._detail(tokens, ids[code]).status_code, 404)

        # Registering into A: its own unit works; B's unit or B's site does not.
        ok = self._register(tokens, project_id=self.PROJECT_ID, org_unit_id=str(a["A1"].org_unit_id))
        self.assertEqual(ok.status_code, 201, ok.get_json())
        before = db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister))
        for fields in ({"org_unit_id": str(b["B1"].org_unit_id)},
                       {"site_id": self.OTHER_SITE_ID, "org_unit_id": str(a["A1"].org_unit_id)}):
            refused = self._register(tokens, project_id=self.PROJECT_ID, **fields)
            self.assertEqual((refused.status_code, refused.get_json()["code"]), (403, "forbidden"), fields)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister)), before)

    def test_a_site_grant_beside_a_unit_grant_sees_its_whole_site_only(self):
        no_unit = self._web_case(deceased_name="No Unit")  # before the tree exists
        self._make_site(self.PROJECT_ID, "DV03", datetime.now(UTC))
        db.session.commit()
        units = self._org(self.PROJECT_ID, "D1", "D2")
        d2_here = self._web_case(deceased_name="D2 Granted Site", org_unit_id=str(units["D2"].org_unit_id))
        d1_there = self._web_case(deceased_name="D1 Other Site", site_id="DV03",
                                  org_unit_id=str(units["D1"].org_unit_id))
        d2_there = self._web_case(deceased_name="D2 Other Site", site_id="DV03",
                                  org_unit_id=str(units["D2"].org_unit_id))
        worker = self._get_or_make_user("device.mixed@test.local", PASSWORD)
        self._unit_grant(worker, units["D1"])
        project_site_id = db.session.scalar(sa.select(VaProjectSites.project_site_id).where(
            VaProjectSites.project_id == self.PROJECT_ID, VaProjectSites.site_id == self.SITE_ID))
        db.session.add(VaUserAccessGrants(
            user_id=worker.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.project_site,
            project_site_id=project_site_id, notes="device site grant", grant_status=VaStatuses.active,
        ))
        db.session.commit()
        _device, tokens = self._session(email="device.mixed@test.local")

        listed = self._ids(self._cases(tokens))
        # The site grant wins on its own site, unit or none...
        self.assertIn(str(no_unit.death_id), listed)
        self.assertIn(str(d2_here.death_id), listed)
        # ...and the unit grant alone holds on the other site.
        self.assertIn(str(d1_there.death_id), listed)
        self.assertNotIn(str(d2_there.death_id), listed)
        for death in (no_unit, d2_here, d1_there):
            self.assertEqual(self._detail(tokens, death.death_id).status_code, 200)
        self.assertEqual(self._detail(tokens, d2_there.death_id).status_code, 404)
        # The per-project picker has no site: it offers the union over sites,
        # the whole tree some site's grant allows.
        picker = self._units(self.PROJECT_ID, self._bearer(tokens)).get_json()
        self.assertEqual({u["unit_code"] for u in picker["units"]}, {"D1", "D2"})
        self.assertFalse(picker["scoped"])

    def test_list_breaks_updated_at_ties_on_death_id(self):
        _device, tokens = self._session()
        cases = [self._web_case(deceased_name=f"Tie {n}") for n in range(4)]
        db.session.execute(sa.update(VaDeathRegister).where(
            VaDeathRegister.death_id.in_([c.death_id for c in cases])
        ).values(updated_at=datetime(2030, 9, 1, 8, 0, 0, 123456, tzinfo=UTC), next_visit_at=None))
        db.session.commit()
        expected = [str(d) for d in sorted((c.death_id for c in cases), reverse=True)]
        for limit, sizes in ((2, [2, 2]), (3, [3, 1])):
            pages, cursor = [], None
            while True:
                body = self._cases(tokens, limit=limit, **({"cursor": cursor} if cursor else {})).get_json()
                pages.append([row["death_id"] for row in body["cases"]])
                cursor = body["next_cursor"]
                if not cursor:
                    break
            # A final page of exactly ``limit`` rows already ends the paging.
            self.assertEqual([len(p) for p in pages], sizes, limit)
            self.assertEqual([i for p in pages for i in p], expected, limit)

    def test_va_sid_only_to_the_interviewer_whose_draft_became_the_submission(self):
        _device, tokens = self._session()
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        theirs = self._web_case(deceased_name="Teammate Interview")
        mine = self._web_case(deceased_name="My Interview")
        their_sid = self._upload(teammate_tokens, death_id=str(theirs.death_id)).get_json()["va_sid"]
        my_sid = self._upload(tokens, death_id=str(mine.death_id)).get_json()["va_sid"]
        self.assertTrue(their_sid and my_sid)

        self.assertEqual(self._detail(teammate_tokens, theirs.death_id).get_json()["case"]["va_sid"], their_sid)
        self.assertEqual(self._detail(tokens, mine.death_id).get_json()["case"]["va_sid"], my_sid)
        self.assertIsNone(self._detail(tokens, theirs.death_id).get_json()["case"]["va_sid"])
        listed = {row["death_id"]: row["va_sid"] for row in self._cases(tokens).get_json()["cases"]}
        self.assertEqual(listed[str(mine.death_id)], my_sid)
        self.assertIsNone(listed[str(theirs.death_id)])
        teammate_list = {row["death_id"]: row["va_sid"] for row in self._cases(teammate_tokens).get_json()["cases"]}
        self.assertEqual(teammate_list[str(theirs.death_id)], their_sid)
        self._login(str(self.interviewer.user_id))
        rows = {row["death_id"]: row for row in self.client.get("/api/v1/intake/cases").get_json()["cases"]}
        self.assertEqual(rows[str(mine.death_id)]["va_sid"], my_sid)
        self.assertIsNone(rows[str(theirs.death_id)]["va_sid"])
        browser = self.client.get(f"/api/v1/intake/cases/{theirs.death_id}").get_json()["case"]
        self.assertEqual(browser["state"], "submitted")
        self.assertIsNone(browser["va_sid"])
        # The supervisor row keeps every case's va_sid.
        death = db.session.get(VaDeathRegister, theirs.death_id)
        self.assertEqual(intake_svc.serialize_supervised_row(self.interviewer, death, None, None, None)["va_sid"],
                         their_sid)

    def test_va_sid_goes_to_the_submitter_not_the_case_starter(self):
        _device, tokens = self._session()
        teammate = self._get_or_make_user("device.teammate@test.local", PASSWORD)
        _device2, teammate_tokens = self._session(email="device.teammate@test.local")
        case = self._web_case(deceased_name="Shared Interview")
        # The teammate starts the case in the browser; this interviewer's upload wins.
        intake_svc.start_draft(teammate, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=case.death_id)
        db.session.commit()
        before = self._detail(tokens, case.death_id).get_json()["case"]
        self.assertIs(before["other_draft_active"], True)
        self.assertIsNotNone(before["other_draft_started_at"])
        sid = self._upload(tokens, death_id=str(case.death_id)).get_json()["va_sid"]
        self.assertTrue(sid)
        self.assertEqual(self._detail(tokens, case.death_id).get_json()["case"]["va_sid"], sid)
        theirs = self._detail(teammate_tokens, case.death_id).get_json()["case"]
        self.assertIsNone(theirs["va_sid"])
        self.assertIs(theirs["started_by_me"], True)
        # The case row in the list agrees.
        listed = {row["death_id"]: row["va_sid"] for row in self._cases(tokens).get_json()["cases"]}
        self.assertEqual(listed[str(case.death_id)], sid)
        listed = {row["death_id"]: row["va_sid"] for row in self._cases(teammate_tokens).get_json()["cases"]}
        self.assertIsNone(listed[str(case.death_id)])

    def test_upload_completes_the_interviewers_own_open_browser_draft(self):
        _device, tokens = self._session()
        case = self._web_case(deceased_name="Resumed Interview")
        draft = intake_svc.start_draft(
            self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=case.death_id)
        draft_id = draft.draft_id
        db.session.commit()
        client_draft_id = uuid.uuid4()
        response = self._upload(tokens, client_draft_id=client_draft_id, death_id=str(case.death_id))
        self.assertEqual(response.status_code, 201, response.get_json())
        rows = db.session.scalars(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == case.death_id, VaWebIntakeDraft.user_id == self.interviewer.user_id)).all()
        self.assertEqual([r.draft_id for r in rows], [draft_id])
        self.assertEqual((rows[0].status, rows[0].client_draft_id, rows[0].va_sid),
                         ("submitted", client_draft_id, response.get_json()["va_sid"]))
        self.assertTrue(rows[0].answers_sha256)
        self.assertIs(response.get_json()["superseded"], False)
        # A resend is still the same result.
        again = self._upload(tokens, client_draft_id=client_draft_id, death_id=str(case.death_id))
        self.assertEqual(again.get_json()["va_sid"], response.get_json()["va_sid"])

    # ── outstanding ────────────────────────────────────────────────────────

    def test_outstanding_report_is_stored_on_the_session(self):
        _device, tokens = self._session()
        response = self.client.post(f"{INTAKE}/outstanding", json={"count": 2, "unique_ids": ["DV01-2", "DV01-1"]},
                                    headers=self._bearer(tokens))
        self.assertEqual(response.status_code, 200)
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual((row.outstanding_count, row.outstanding_unique_ids), (2, ["DV01-1", "DV01-2"]))

        rotated = self._refresh(tokens["refresh_token"], count=0, unique_ids=[])
        self.assertEqual(rotated.status_code, 200)
        db.session.refresh(row)
        self.assertEqual((row.outstanding_count, row.outstanding_unique_ids), (0, []))

        bad = self.client.post(f"{INTAKE}/outstanding", json={"count": -1}, headers=self._bearer(rotated.get_json()))
        self.assertEqual(bad.status_code, 400)

    def test_outstanding_report_stores_client_draft_ids(self):
        _device, tokens = self._session()
        a, b = uuid.uuid4(), uuid.uuid4()
        response = self.client.post(f"{INTAKE}/outstanding", json={
            "count": 2, "unique_ids": [], "client_draft_ids": [str(b).upper(), str(a)],
        }, headers=self._bearer(tokens))
        self.assertEqual(response.status_code, 200)
        row = db.session.scalar(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.user_id == self.interviewer.user_id))
        self.assertEqual(row.outstanding_client_draft_ids, sorted([str(a), str(b)]))
        self.assertEqual(row.outstanding_unique_ids, [])

        rotated = self._refresh(tokens["refresh_token"], count=1, client_draft_ids=[str(a)])
        self.assertEqual(rotated.status_code, 200)
        db.session.refresh(row)
        self.assertEqual(row.outstanding_client_draft_ids, [str(a)])

        for bad_ids in (["not-a-uuid"], [1], "x", [str(uuid.uuid4()) for _ in range(devices.OUTSTANDING_MAX_IDS + 1)]):
            bad = self.client.post(f"{INTAKE}/outstanding", json={"count": 0, "client_draft_ids": bad_ids},
                                   headers=self._bearer(rotated.get_json()))
            self.assertEqual(bad.status_code, 400, bad_ids)

        self._login(str(self.base_admin_id))
        listed = self.client.get(f"/admin/api/projects/{self.PROJECT_ID}/devices").get_json()["devices"]
        self.assertEqual(listed[0]["sessions"][0]["outstanding_client_draft_ids"], [str(a)])

    # ── admin ──────────────────────────────────────────────────────────────

    def test_admin_endpoints_are_admin_only_and_csrf_checked(self):
        url = f"/admin/api/projects/{self.PROJECT_ID}/device-enrolments"
        self._login(str(self.interviewer.user_id))
        self.assertEqual(self.client.post(url, json={}, headers=self._csrf_headers()).status_code, 403)
        self.assertEqual(self.client.get(f"/admin/api/projects/{self.PROJECT_ID}/devices").status_code, 403)
        self._login(str(self.base_project_pi_id))
        self.assertEqual(self.client.post(url, json={}, headers=self._csrf_headers()).status_code, 403)

        self._login(str(self.base_admin_id))
        self.assertEqual(self.client.post(url, json={}).status_code, 400)  # no CSRF token
        created = self.client.post(url, json={"expires_in_minutes": 30, "max_uses": 3}, headers=self._csrf_headers())
        self.assertEqual(created.status_code, 201, created.get_json())
        body = created.get_json()
        self.assertEqual(created.headers["Cache-Control"], "no-store")
        qr = json.loads(body["qr_payload"])
        self.assertEqual(qr, {"v": 1, "server": self.app.config["DEVICE_PUBLIC_URL"],
                              "enroll": body["code"], "project": self.PROJECT_ID})
        self.assertTrue(body["qr_svg"].startswith("<svg"))
        self.assertEqual(body["max_uses"], 3)
        self.assertIsNone(db.session.scalar(sa.select(AuthDeviceEnrolmentCode).where(
            AuthDeviceEnrolmentCode.code_hash == body["code"])))

        bad = self.client.post(url, json={"max_uses": 0}, headers=self._csrf_headers())
        self.assertEqual(bad.status_code, 400)

    def test_device_public_url_rules(self):
        problem = devices.device_public_url_problem
        self.assertIsNone(problem("https://digitva.example.org", allow_insecure=False))
        self.assertIsNone(problem("http://10.0.2.2:8051", allow_insecure=False))
        self.assertIsNone(problem("http://localhost:8051", allow_insecure=False))
        self.assertIsNotNone(problem("http://digitva.example.org", allow_insecure=False))
        self.assertIsNone(problem("http://digitva.example.org", allow_insecure=True))
        self.assertIsNotNone(problem("", allow_insecure=True))
        self.assertIsNotNone(problem("ftp://x", allow_insecure=True))

    def test_an_http_device_url_refuses_enrolment_codes_outside_development(self):
        url = f"/admin/api/projects/{self.PROJECT_ID}/device-enrolments"
        self._login(str(self.base_admin_id))
        with mock.patch.dict(self.app.config, {"DEVICE_PUBLIC_URL": "http://digitva.example.org"}), \
                mock.patch.object(devices, "_insecure_device_url_allowed", return_value=False):
            refused = self.client.post(url, json={}, headers=self._csrf_headers())
        self.assertEqual(refused.status_code, 503)
        self.assertNotIn("code", refused.get_json())
        with mock.patch.dict(self.app.config, {"DEVICE_PUBLIC_URL": "https://digitva.example.org"}), \
                mock.patch.object(devices, "_insecure_device_url_allowed", return_value=False):
            self.assertEqual(self.client.post(url, json={}, headers=self._csrf_headers()).status_code, 201)

    def test_admin_revoke_kills_every_session_on_the_device(self):
        device, tokens = self._session()
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(tokens)).status_code, 200)
        self._login(str(self.base_admin_id))
        listed = self.client.get(f"/admin/api/projects/{self.PROJECT_ID}/devices").get_json()["devices"]
        self.assertEqual(listed[0]["device_id"], device["device_id"])
        self.assertEqual(listed[0]["sessions"][0]["user_name"], self.interviewer.name)
        self.assertNotIn("secret_hash", json.dumps(listed))

        self.assertEqual(self.client.post(f"/admin/api/devices/{device['device_id']}/revoke").status_code, 400)
        revoked = self.client.post(f"/admin/api/devices/{device['device_id']}/revoke", headers=self._csrf_headers())
        self.assertEqual(revoked.get_json()["sessions_ended"], 1)
        self.client.delete_cookie("session")
        self.assertEqual(self.client.get(ME_ACCESS, headers=self._bearer(tokens)).status_code, 401)
        self.assertEqual(self._refresh(tokens["refresh_token"]).get_json()["code"], "session_revoked")

    # ── logs ───────────────────────────────────────────────────────────────

    def test_no_credential_reaches_the_logs(self):
        with self.assertLogs(level=logging.DEBUG) as captured:
            logging.getLogger("app").info("device test marker")
            code = self._code()
            device = self._enrol(code)
            _device, tokens = self._session(device)
            refreshed = self._refresh(tokens["refresh_token"]).get_json()
            self._sign_in(device, password="wrong-password")
            self._upload(refreshed)
        text = "\n".join(captured.output)
        self.assertIn("device test marker", text)
        self.assertIn(device["device_id"], text)
        for secret in (code, device["device_secret"], tokens["access_token"], tokens["refresh_token"],
                       refreshed["access_token"], refreshed["refresh_token"], PASSWORD, "wrong-password",
                       "device.interviewer@test.local", "Bina"):
            self.assertNotIn(secret, text)

    # ── profile recovery and deletion (mobile-sign-in.md section 10) ──────

    def _live(self, device, user):
        return db.session.scalars(sa.select(AuthDeviceSession).where(
            AuthDeviceSession.device_id == uuid.UUID(device["device_id"]),
            AuthDeviceSession.user_id == user.user_id,
            AuthDeviceSession.revoked_at.is_(None),
        )).all()

    def _delete_profile(self, device, user, **body):
        return self.client.post(f"{API}/profile-deletions", json={
            "device_id": device["device_id"], "device_secret": device["device_secret"],
            "user_id": str(user.user_id), **body,
        })

    def _deletion_events(self, user):
        return db.session.scalars(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.user_id == user.user_id,
            AuthSecurityEvent.event_type == "device_profile_deleted",
        )).all()

    def test_recovery_without_reset_copy_signs_in_then_out_leaving_other_profiles(self):
        device, mine = self._session()
        _device, theirs = self._session(device, email="device.teammate@test.local")
        # The forgotten-PIN profile signs in again with its password ...
        _device, again = self._session(device)
        self.assertEqual(len(self._live(device, self.interviewer)), 1)
        # ... and signs out: its session ends, the teammate's does not.
        self.assertEqual(self.client.delete(f"{API}/sessions/current", headers=self._bearer(again)).status_code, 204)
        db.session.expire_all()
        self.assertEqual(self._live(device, self.interviewer), [])
        self.assertEqual(len(self._live(device, self.teammate)), 1)
        self.assertEqual(self._refresh(theirs["refresh_token"]).status_code, 200)
        self.assertIsNone(db.session.get(AuthDevice, uuid.UUID(device["device_id"])).revoked_at)

    def test_profile_deletion_is_audited_ends_only_that_profile_and_is_idempotent(self):
        device, _mine = self._session()
        _device, _theirs = self._session(device, email="device.teammate@test.local")
        response = self._delete_profile(device, self.interviewer, unsent_count=None, loss_confirmed=True)
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertEqual(response.get_json(), {"recorded": True})
        db.session.expire_all()
        self.assertEqual(self._live(device, self.interviewer), [])
        self.assertEqual(len(self._live(device, self.teammate)), 1)
        events = self._deletion_events(self.interviewer)
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].detail, {
            "device_id": device["device_id"], "unsent_count_known": False, "unsent_count": None,
            "loss_confirmed": True, "sessions_ended": 1,
        })
        retry = self._delete_profile(device, self.interviewer, unsent_count=None, loss_confirmed=True)
        self.assertEqual(retry.status_code, 200)
        self.assertEqual(retry.get_json(), {"recorded": False})
        self.assertEqual(len(self._deletion_events(self.interviewer)), 1)
        # Re-added and deleted again: a new record.
        self._session(device)
        self.assertEqual(self._delete_profile(device, self.interviewer, unsent_count=0).status_code, 201)
        self.assertEqual(len(self._deletion_events(self.interviewer)), 2)

    def test_profile_deletion_refuses_unsent_work_and_unconfirmed_unknown_count(self):
        device, _mine = self._session()
        response = self._delete_profile(device, self.interviewer, unsent_count=3)
        self.assertEqual((response.status_code, response.get_json()["code"]), (409, "unsent_work"))
        response = self._delete_profile(device, self.interviewer, unsent_count=None)
        self.assertEqual((response.status_code, response.get_json()["code"]), (400, "confirmation_required"))
        response = self._delete_profile(device, self.interviewer, unsent_count="2")
        self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"))
        db.session.expire_all()
        self.assertEqual(len(self._live(device, self.interviewer)), 1)
        self.assertEqual(self._deletion_events(self.interviewer), [])

    def test_profile_deletion_refuses_another_device_and_bad_credentials(self):
        device, _mine = self._session()
        other_device = self._enrol()
        response = self._delete_profile(other_device, self.interviewer, unsent_count=0)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "profile_not_on_device"))
        response = self._delete_profile(device, self.teammate, unsent_count=0)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "profile_not_on_device"))
        response = self._delete_profile({**device, "device_secret": "wrong"}, self.interviewer, unsent_count=0)
        self.assertEqual((response.status_code, response.get_json()["code"]), (401, "device_invalid"))
        response = self.client.post(f"{API}/profile-deletions", json={"user_id": str(self.interviewer.user_id)})
        self.assertEqual(response.status_code, 401)
        db.session.expire_all()
        self.assertEqual(len(self._live(device, self.interviewer)), 1)
        self.assertEqual(self._deletion_events(self.interviewer), [])

    # ── case numbers (docs/policy/case-numbers.md, digitva-awv5d) ──────────

    def _case_number_shape(self, value, project_id=None):
        self.assertRegex(value, rf"^{project_id or self.PROJECT_ID}-[0-9]{{6,}}$")

    def test_case_number_enrolment_and_outstanding_carry_the_device_code(self):
        device = self._enrol()
        self.assertRegex(device["device_code"], r"^[A-HJKMNP-RT-Z][0-9]{4}$")
        row = db.session.get(AuthDevice, uuid.UUID(device["device_id"]))
        self.assertEqual(row.device_code, device["device_code"])
        other = self._enrol()
        self.assertNotEqual(other["device_code"], device["device_code"])
        _device, tokens = self._session(device)
        reply = self.client.post(f"{INTAKE}/outstanding", json={"count": 0}, headers=self._bearer(tokens))
        self.assertEqual((reply.status_code, reply.get_json()), (200, {"device_code": device["device_code"]}))

    def test_case_number_offline_registration_resend_keeps_number_and_alias(self):
        device, tokens = self._session()
        client_death_id = uuid.uuid4()
        # The phone claims another code; only its counter is used.
        created = self._register(tokens, client_death_id, phone_case_seq=3, device_code="Z9999")
        self.assertEqual(created.status_code, 201, created.get_json())
        case = created.get_json()["case"]
        self._case_number_shape(case["unique_id"])
        self.assertEqual(case["phone_alias"], f"{device['device_code']}-003")
        death = db.session.get(VaDeathRegister, uuid.UUID(case["death_id"]))
        self.assertEqual(death.unique_id, f"{self.PROJECT_ID}-{death.death_number:06d}")

        # The reply was lost; the phone sends the same registration again.
        again = self._register(tokens, client_death_id, phone_case_seq=3)
        self.assertEqual(again.status_code, 200)
        self.assertEqual((again.get_json()["case"]["unique_id"], again.get_json()["case"]["phone_alias"]),
                         (case["unique_id"], case["phone_alias"]))
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister).where(
            VaDeathRegister.client_death_id == client_death_id)), 1)
        listed = {c["death_id"]: c for c in self._cases(tokens).get_json()["cases"]}
        self.assertEqual(listed[case["death_id"]]["phone_alias"], case["phone_alias"])

    def test_case_number_taken_phone_alias_keeps_the_case_without_it(self):
        device, tokens = self._session()
        first = self._register(tokens, phone_case_seq=7)
        self.assertEqual(first.get_json()["case"]["phone_alias"], f"{device['device_code']}-007")
        # A phone that repeats its counter: the case is stored, without an alias.
        second = self._register(tokens, phone_case_seq=7)
        self.assertEqual(second.status_code, 201, second.get_json())
        self.assertIsNone(second.get_json()["case"]["phone_alias"])
        self._case_number_shape(second.get_json()["case"]["unique_id"])
        # Without a counter, no alias either.
        self.assertIsNone(self._register(tokens).get_json()["case"]["phone_alias"])

    def test_case_number_refusal_resend_keeps_number_and_alias(self):
        device, tokens = self._session()
        body = {"project_id": self.PROJECT_ID, "site_id": self.SITE_ID, "client_draft_id": str(uuid.uuid4()),
                "refusal_age_group": "65_plus", "refusal_sex": "female", "who_consent": "no",
                "phone_case_seq": 21}
        first = self.client.post(f"{INTAKE}/refusals", json=body, headers=self._bearer(tokens))
        self.assertEqual(first.status_code, 201, first.get_json())

        def case():
            db.session.expire_all()
            draft = db.session.scalar(sa.select(VaWebIntakeDraft).where(
                VaWebIntakeDraft.client_draft_id == uuid.UUID(body["client_draft_id"])))
            death = db.session.get(VaDeathRegister, draft.death_id)
            return death.death_id, death.unique_id, death.phone_alias

        created = case()
        self._case_number_shape(created[1])
        self.assertEqual(created[2], f"{device['device_code']}-021")
        # The reply was lost; the phone sends the same refusal again.
        again = self.client.post(f"{INTAKE}/refusals", json=body, headers=self._bearer(tokens))
        self.assertEqual(again.status_code, 200, again.get_json())
        self.assertEqual(case(), created)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.client_draft_id == uuid.UUID(body["client_draft_id"]))), 1)

    def test_case_number_direct_upload_numbers_case_and_interview_once(self):
        device, tokens = self._session()
        client_draft_id = uuid.uuid4()
        first = self._upload(tokens, client_draft_id, phone_case_seq=12)
        self.assertEqual(first.status_code, 201, first.get_json())
        body = first.get_json()
        self._case_number_shape(body["case"]["unique_id"])
        self.assertEqual(body["case"]["phone_alias"], f"{device['device_code']}-012")
        self.assertEqual(body["interview_seq"], 1)
        submission = db.session.get(VaSubmissions, body["va_sid"])
        self.assertEqual((submission.case_number, submission.interview_seq), (body["case"]["unique_id"], 1))

        again = self._upload(tokens, client_draft_id, phone_case_seq=99)
        self.assertEqual(again.status_code, 200)
        self.assertEqual((again.get_json()["case"]["unique_id"], again.get_json()["case"]["phone_alias"],
                          again.get_json()["interview_seq"]),
                         (body["case"]["unique_id"], body["case"]["phone_alias"], 1))
        detail = self._detail(tokens, body["case"]["death_id"]).get_json()["case"]
        self.assertEqual((detail["phone_alias"], detail["interview_seq"]), (body["case"]["phone_alias"], 1))
        # The draft carries them too (Collect's case strip reads the draft).
        draft = intake_svc.find_device_upload(self.interviewer, client_draft_id)
        expected = {"case_number": body["case"]["unique_id"], "interview_seq": 1,
                    "phone_alias": body["case"]["phone_alias"]}
        for serialized in (intake_svc.serialize_draft(draft), intake_svc.serialize_drafts([draft])[0]):
            self.assertEqual({k: serialized[k] for k in expected}, expected)

    def test_case_number_interview_seq_follows_order_of_receipt(self):
        from app.services import case_number_service

        _device, tokens = self._session()
        sids = [self._upload(tokens).get_json()["va_sid"] for _ in range(2)]
        subs = [db.session.get(VaSubmissions, sid) for sid in sids]
        self.assertTrue(all(s.case_number for s in subs))
        for s in subs:
            s.case_number = s.interview_seq = None
        db.session.flush()
        for s in subs:
            case_number_service.number_submission(s, self.PROJECT_ID, "DEV01-999999")
        self.assertEqual([(s.case_number, s.interview_seq) for s in subs],
                         [("DEV01-999999", 1), ("DEV01-999999", 2)])
        # Numbered already: a revision keeps its number.
        case_number_service.number_submission(subs[0], self.PROJECT_ID, "DEV01-000001")
        self.assertEqual((subs[0].case_number, subs[0].interview_seq), ("DEV01-999999", 1))

    def test_case_number_interview_seq_retries_when_another_interview_takes_the_place(self):
        from app.services import case_number_service

        _device, tokens = self._session()
        sids = [self._upload(tokens).get_json()["va_sid"] for _ in range(2)]
        subs = [db.session.get(VaSubmissions, sid) for sid in sids]
        for s in subs:
            s.case_number = s.interview_seq = None
        db.session.flush()
        case_number_service.number_submission(subs[0], self.PROJECT_ID, "DEV01-999998")
        self.assertEqual((subs[0].case_number, subs[0].interview_seq), ("DEV01-999998", 1))
        # A concurrent writer took /1 after this one read the place: the first
        # read is stale, the unique constraint refuses it and the retry reads again.
        real_scalar = db.session.scalar
        reads = []

        def stale_then_real(*args, **kwargs):
            reads.append(1)
            return 1 if len(reads) == 1 else real_scalar(*args, **kwargs)

        with mock.patch.object(db.session, "scalar", side_effect=stale_then_real):
            case_number_service.number_submission(subs[1], self.PROJECT_ID, "DEV01-999998")
        self.assertEqual(len(reads), 2)
        db.session.expire_all()
        self.assertEqual([(db.session.get(VaSubmissions, sid).case_number, db.session.get(VaSubmissions, sid).interview_seq)
                          for sid in sids], [("DEV01-999998", 1), ("DEV01-999998", 2)])

    def test_case_number_sequences_are_per_project(self):
        from app.services import case_number_service

        a1, a2 = case_number_service.allocate(self.PROJECT_ID), case_number_service.allocate(self.PROJECT_ID)
        b1 = case_number_service.allocate(self.OTHER_PROJECT_ID)
        self.assertEqual(a2[0], a1[0] + 1)
        self._case_number_shape(a1[1])
        self._case_number_shape(b1[1], self.OTHER_PROJECT_ID)
        self.assertEqual(case_number_service.format_case_number("P", 1234567), "P-1234567")

    def test_case_number_sequence_behind_its_data_heals_itself(self):
        """A partial restore left the sequence below numbers in use (a register
        row and an interview without one): allocate skips them and moves it up."""
        from app.models.map_case_number_aliases import case_number_sequence
        from app.services import case_number_service

        _device, tokens = self._session()
        death = db.session.get(VaDeathRegister, uuid.UUID(self._register(tokens).get_json()["case"]["death_id"]))
        sub = db.session.get(VaSubmissions, self._upload(tokens).get_json()["va_sid"])
        sub.case_number, sub.interview_seq = f"{self.PROJECT_ID}-{death.death_number + 50:06d}", 1
        db.session.commit()
        name = case_number_sequence(db.session.connection(), self.PROJECT_ID)
        db.session.execute(sa.text("SELECT setval(CAST(:n AS regclass), :v)"),
                           {"n": name, "v": death.death_number - 1})
        number, label = case_number_service.allocate(self.PROJECT_ID)
        self.assertGreater(number, death.death_number + 50)
        self.assertEqual(label, f"{self.PROJECT_ID}-{number:06d}")
        self.assertFalse(db.session.scalar(sa.select(sa.exists().where(VaSubmissions.case_number == label))))
        self.assertGreaterEqual(db.session.scalar(sa.text(f"SELECT last_value FROM {name}")), number)
        self.assertEqual(case_number_service.allocate(self.PROJECT_ID)[0], number + 1)

    def test_case_number_allocate_gives_up_with_a_clear_error(self):
        from app.services import case_number_service

        # Every draw is taken and raising does not help: bounded, then a clear error.
        connection = mock.Mock()
        connection.execute.return_value.scalar_one.side_effect = [1, True] * case_number_service._SEQ_TRIES
        with mock.patch.object(case_number_service, "ensure_case_number_sequence", return_value='"s"'), \
                mock.patch.object(case_number_service, "raise_sequence_above_max") as raised:
            with self.assertRaisesRegex(RuntimeError, "unused case number"):
                case_number_service.allocate(self.PROJECT_ID, connection)
        self.assertEqual(raised.call_count, case_number_service._SEQ_TRIES)

    def test_case_number_backfill_dry_run_apply_and_rerun(self):
        from app.models import MapCaseNumberAlias
        from app.services import case_number_service

        old_case = self._web_case()
        old_case.unique_id = f"U1-{old_case.death_number:06d}"
        draft = intake_svc.start_draft(self.interviewer, project_id=self.PROJECT_ID, site_id=self.SITE_ID,
                                       death_id=old_case.death_id)
        draft.unique_id = old_case.unique_id
        _device, tokens = self._session()
        linked_sid = self._upload(tokens).get_json()["va_sid"]
        earlier_sid = self._upload(tokens).get_json()["va_sid"]
        lone_sid = self._upload(tokens).get_json()["va_sid"]
        lone = db.session.get(VaSubmissions, lone_sid)
        masked = lone.va_uniqueid_masked
        payload_id = lone.active_payload_version_id
        payload_before = dict(db.session.get(VaSubmissionPayloadVersion, payload_id).payload_data)
        # Two interviews of the old case from before the numbers, received in
        # the other order: /1 and /2 follow submission time.
        for sid, when in ((linked_sid, datetime(2026, 1, 2)), (earlier_sid, datetime(2026, 1, 1))):
            sub = db.session.get(VaSubmissions, sid)
            sub.case_number = sub.interview_seq = None
            sub.va_submission_date = when
            db.session.execute(sa.update(VaWebIntakeDraft).where(VaWebIntakeDraft.va_sid == sid)
                               .values(death_id=old_case.death_id))
        # A submission with no case at all (an older ODK interview).
        db.session.execute(sa.update(VaWebIntakeDraft).where(VaWebIntakeDraft.va_sid == lone_sid).values(va_sid=None))
        db.session.execute(sa.update(VaDeathRegister).where(VaDeathRegister.va_sid == lone_sid).values(va_sid=None))
        lone.case_number = lone.interview_seq = None
        # Training copies are numbered too (owner, 2026-12-16): move this one
        # to the training project's form.
        from app.services.training_demo_service import TRAINING_PROJECT_ID

        if db.session.get(VaProjectMaster, TRAINING_PROJECT_ID) is None:
            self._make_project(TRAINING_PROJECT_ID, "TR01", datetime.now(UTC))
        lone.va_form_id = db.session.scalar(sa.select(VaForms.form_id).where(VaForms.project_id == TRAINING_PROJECT_ID))
        uncoded = db.session.get(AuthDevice, uuid.UUID(_device["device_id"]))
        uncoded.device_code = None
        db.session.commit()

        dry = case_number_service.backfill()
        for key in ("register_renumbered", "drafts_renumbered", "case_submissions_numbered",
                    "unlinked_submissions_numbered", "devices_coded"):
            self.assertGreaterEqual(dry[key], 1, key)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaDeathRegister, old_case.death_id).unique_id[:3], "U1-")
        self.assertIsNone(db.session.get(VaSubmissions, lone_sid).case_number)

        case_number_service.backfill(apply=True, batch_size=2)
        db.session.expire_all()
        renumbered = db.session.get(VaDeathRegister, old_case.death_id)
        self.assertEqual(renumbered.unique_id, f"{self.PROJECT_ID}-{renumbered.death_number:06d}")
        alias = db.session.scalar(sa.select(MapCaseNumberAlias).where(
            MapCaseNumberAlias.alias == f"U1-{renumbered.death_number:06d}"))
        self.assertEqual((alias.kind, alias.death_id), ("old_unique_id", old_case.death_id))
        self.assertEqual(db.session.get(VaWebIntakeDraft, draft.draft_id).unique_id, renumbered.unique_id)
        self.assertEqual([(db.session.get(VaSubmissions, sid).case_number, db.session.get(VaSubmissions, sid).interview_seq)
                          for sid in (earlier_sid, linked_sid)],
                         [(renumbered.unique_id, 1), (renumbered.unique_id, 2)])
        lone = db.session.get(VaSubmissions, lone_sid)
        self.assertEqual(lone.interview_seq, 1)
        self._case_number_shape(lone.case_number, TRAINING_PROJECT_ID)
        self.assertEqual(lone.va_uniqueid_masked, masked)
        self.assertEqual(db.session.get(VaSubmissionPayloadVersion, payload_id).payload_data, payload_before)
        self.assertRegex(db.session.get(AuthDevice, uncoded.device_id).device_code, r"^[A-HJKMNP-RT-Z][0-9]{4}$")
        # The sequence is above every number now in use.
        self.assertGreater(case_number_service.allocate(self.PROJECT_ID)[0], renumbered.death_number)

        rerun = case_number_service.backfill(apply=True)
        self.assertEqual(set(rerun.values()), {0}, rerun)

    def test_case_number_backfill_interrupted_then_resumed_numbers_each_once(self):
        from app.services import case_number_service

        _device, tokens = self._session()
        sids = [self._upload(tokens).get_json()["va_sid"] for _ in range(3)]
        for sid in sids:
            db.session.execute(sa.update(VaWebIntakeDraft).where(VaWebIntakeDraft.va_sid == sid).values(va_sid=None))
            db.session.execute(sa.update(VaDeathRegister).where(VaDeathRegister.va_sid == sid).values(va_sid=None))
            db.session.get(VaSubmissions, sid).case_number = None
            db.session.get(VaSubmissions, sid).interview_seq = None
        db.session.commit()
        self.assertGreaterEqual(case_number_service.backfill()["unlinked_submissions_numbered"], 3)

        real_allocate = case_number_service.allocate
        calls = []

        def die_on_second(*args, **kwargs):
            calls.append(1)
            if len(calls) == 2:
                raise RuntimeError("worker killed")
            return real_allocate(*args, **kwargs)

        with mock.patch.object(case_number_service, "allocate", side_effect=die_on_second):
            with self.assertRaises(RuntimeError):
                case_number_service.backfill(apply=True, batch_size=1, actor="first-run")
        db.session.rollback()
        db.session.expire_all()
        before = {sid: db.session.get(VaSubmissions, sid).case_number for sid in sids}
        done = {sid: number for sid, number in before.items() if number}
        self.assertEqual(len(done), 1, before)

        case_number_service.backfill(apply=True, batch_size=1, actor="second-run")
        db.session.expire_all()
        after = {sid: (db.session.get(VaSubmissions, sid).case_number, db.session.get(VaSubmissions, sid).interview_seq)
                 for sid in sids}
        # The batch committed before the failure keeps its number; the rest get their own.
        self.assertEqual({sid: after[sid][0] for sid in done}, done)
        self.assertTrue(all(number and seq == 1 for number, seq in after.values()), after)
        self.assertEqual(len({number for number, _ in after.values()}), 3)
        self.assertEqual(set(case_number_service.backfill().values()), {0})
        # One audit record per applied run, actor and counts only.
        events = db.session.scalars(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.event_type == "case_numbers_backfill")
            .order_by(AuthSecurityEvent.occurred_at)).all()
        self.assertEqual([e.detail["actor"] for e in events][-2:], ["first-run", "second-run"])
        self.assertEqual(set(events[-1].detail), {"actor", "batch_size", "counts"})
        self.assertIsNone(events[-1].user_id)

    def test_case_number_backfill_apply_needs_backup_verified(self):
        runner = self.app.test_cli_runner()
        refused = runner.invoke(args=["case-numbers", "backfill", "--apply", "--actor", "ops"])
        self.assertNotEqual(refused.exit_code, 0)
        self.assertIn("--backup-verified", refused.output)
        no_actor = runner.invoke(args=["case-numbers", "backfill", "--apply", "--backup-verified"])
        self.assertNotEqual(no_actor.exit_code, 0)
        self.assertIn("--actor", no_actor.output)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(AuthSecurityEvent).where(
            AuthSecurityEvent.event_type == "case_numbers_backfill")), 0)
        dry = runner.invoke(args=["case-numbers", "backfill"])
        self.assertEqual(dry.exit_code, 0, dry.output)
        self.assertTrue(dry.output.startswith("dry run: register_renumbered="), dry.output)
        applied = runner.invoke(args=["case-numbers", "backfill", "--apply", "--backup-verified", "--actor", "ops"])
        self.assertEqual(applied.exit_code, 0, applied.output)
        self.assertTrue(applied.output.startswith("applied: "), applied.output)
        db.session.expire_all()
        event = db.session.scalar(sa.select(AuthSecurityEvent).where(
            AuthSecurityEvent.event_type == "case_numbers_backfill"))
        self.assertEqual(event.detail["actor"], "ops")

    def test_case_number_device_code_is_never_reused(self):
        from app.models.map_case_number_aliases import new_device_code

        taken = db.session.get(AuthDevice, uuid.UUID(self._enrol()["device_id"]))
        taken.device_code = "K0001"
        db.session.commit()
        # A unit code of that shape (made before the refusal) is skipped too.
        self._org(self.PROJECT_ID, "K0002")
        with mock.patch("app.models.map_case_number_aliases.secrets") as rand:
            rand.choice.return_value = "K"
            rand.randbelow.side_effect = [1, 2, 3]
            self.assertEqual(new_device_code(db.session.connection()), "K0003")
