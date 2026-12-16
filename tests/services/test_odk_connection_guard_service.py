from datetime import datetime, timedelta, timezone
import uuid
from unittest.mock import Mock, patch

import requests
import sqlalchemy as sa

from app import db
from app.models import MasOdkConnections, VaStatuses
from app.services.odk_connection_guard_service import (
    OdkConnectionCooldownError,
    OdkRequestSlotBusyError,
    guarded_odk_call,
    record_odk_connection_failure,
    record_odk_connection_success,
    reserve_odk_request_slot,
    snapshot_connection_guard_state,
)
from app.utils.credential_crypto import encrypt_credential
from tests.base import BaseTestCase


PEPPER = "test-pepper-do-not-use-in-production"


class OdkConnectionGuardServiceTests(BaseTestCase):
    # The guard service reads and writes its state on its own db.engine
    # connection so that a cooldown survives a rolled-back request, which means
    # it cannot see rows held in an uncommitted class transaction.  These tests
    # therefore commit for real and delete their connections in tearDownClass.
    isolate_in_transaction = False

    BASE_URL = "https://guard.test"

    @classmethod
    def tearDownClass(cls):
        try:
            db.session.query(MasOdkConnections).filter_by(
                base_url=cls.BASE_URL
            ).delete(synchronize_session=False)
            db.session.commit()
        finally:
            super().tearDownClass()

    def _create_connection(self, name=None):
        name = name or f"Guard Test {uuid.uuid4().hex[:8]}"
        username_enc, username_salt = encrypt_credential("guard@test.local", PEPPER)
        password_enc, password_salt = encrypt_credential("secret", PEPPER)
        conn = MasOdkConnections(
            connection_id=uuid.uuid4(),
            connection_name=name,
            base_url=self.BASE_URL,
            username_enc=username_enc,
            username_salt=username_salt,
            password_enc=password_enc,
            password_salt=password_salt,
            status=VaStatuses.active,
        )
        db.session.add(conn)
        db.session.commit()
        return conn

    def test_repeated_retryable_failures_activate_cooldown(self):
        conn = self._create_connection()
        exc = requests.exceptions.ConnectTimeout("timed out")

        for _ in range(self.app.config["ODK_CONNECTION_FAILURE_THRESHOLD"]):
            record_odk_connection_failure(conn.connection_id, exc)

        snapshot = snapshot_connection_guard_state(conn.connection_id)
        self.assertIsNotNone(snapshot)
        self.assertTrue(snapshot.cooldown_active)
        self.assertEqual(
            snapshot.consecutive_failure_count,
            self.app.config["ODK_CONNECTION_FAILURE_THRESHOLD"],
        )
        self.assertIn("timed out", snapshot.last_failure_message)

    def test_success_resets_cooldown_and_failure_count(self):
        conn = self._create_connection()
        db.session.query(MasOdkConnections).filter_by(
            connection_id=conn.connection_id
        ).update(
            {
                "cooldown_until": datetime.now(timezone.utc) + timedelta(minutes=5),
                "consecutive_failure_count": 3,
            }
        )
        db.session.commit()

        record_odk_connection_success(conn.connection_id)

        snapshot = snapshot_connection_guard_state(conn.connection_id)
        self.assertIsNotNone(snapshot)
        self.assertFalse(snapshot.cooldown_active)
        self.assertIsNone(snapshot.cooldown_until)
        self.assertEqual(snapshot.consecutive_failure_count, 0)
        self.assertIsNotNone(snapshot.last_success_at)

    def test_guarded_call_short_circuits_active_cooldown(self):
        conn = self._create_connection()
        db.session.query(MasOdkConnections).filter_by(
            connection_id=conn.connection_id
        ).update(
            {
                "cooldown_until": datetime.now(timezone.utc) + timedelta(minutes=5),
                "last_failure_message": "connect timeout",
            }
        )
        db.session.commit()

        call_count = {"count": 0}

        def _callback():
            call_count["count"] += 1
            return "unreachable"

        with self.assertRaises(OdkConnectionCooldownError):
            guarded_odk_call(_callback, connection_id=conn.connection_id)

        self.assertEqual(call_count["count"], 0)

    def test_reserve_request_slot_applies_configured_spacing(self):
        conn = self._create_connection()
        self.app.config["ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS"] = 0.25

        first_wait = reserve_odk_request_slot(conn.connection_id)
        second_wait = reserve_odk_request_slot(conn.connection_id)

        self.assertEqual(first_wait, 0.0)
        self.assertGreater(second_wait, 0.0)

    def test_bounded_wait_fails_fast_and_leaves_the_queue_untouched(self):
        """The request-path policy: fail fast instead of stalling a worker."""
        conn = self._create_connection()
        key = "ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS"
        original = self.app.config[key]
        self.app.config[key] = 0.25
        self.addCleanup(self.app.config.__setitem__, key, original)

        reserve_odk_request_slot(conn.connection_id)
        before = snapshot_connection_guard_state(
            conn.connection_id
        ).last_request_started_at

        with self.assertRaises(OdkRequestSlotBusyError):
            reserve_odk_request_slot(conn.connection_id, max_wait_seconds=0.0)

        after = snapshot_connection_guard_state(
            conn.connection_id
        ).last_request_started_at
        self.assertEqual(before, after)

        # A caller willing to wait still gets its slot.
        self.assertGreater(
            reserve_odk_request_slot(conn.connection_id, max_wait_seconds=5.0),
            0.0,
        )

    def test_guarded_call_with_a_bound_does_not_run_the_callback_when_busy(self):
        conn = self._create_connection()
        key = "ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS"
        original = self.app.config[key]
        self.app.config[key] = 0.25
        self.addCleanup(self.app.config.__setitem__, key, original)

        calls = {"count": 0}

        def _callback():
            calls["count"] += 1
            return "served"

        self.assertEqual(
            guarded_odk_call(_callback, connection_id=conn.connection_id),
            "served",
        )
        with self.assertRaises(OdkRequestSlotBusyError):
            guarded_odk_call(
                _callback, connection_id=conn.connection_id, max_wait_seconds=0.0
            )
        self.assertEqual(calls["count"], 1)

    def test_bounded_call_fails_on_locked_row_without_reserving(self):
        conn = self._create_connection()
        connection_id = conn.connection_id
        key = "ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS"
        original = self.app.config[key]
        self.app.config[key] = 0.25
        self.addCleanup(self.app.config.__setitem__, key, original)
        before = snapshot_connection_guard_state(connection_id)
        self.assertIsNotNone(before)
        calls = []

        with db.engine.begin() as locker:
            locker.execute(
                sa.select(MasOdkConnections.connection_id)
                .where(MasOdkConnections.connection_id == connection_id)
                .with_for_update()
            ).one()
            with self.assertRaises(OdkRequestSlotBusyError):
                guarded_odk_call(
                    lambda: calls.append(True),
                    connection_id=connection_id,
                    max_wait_seconds=5.0,
                )

        after = snapshot_connection_guard_state(connection_id)
        self.assertIsNotNone(after)
        self.assertEqual(before.last_request_started_at, after.last_request_started_at)
        self.assertEqual(calls, [])
        self.assertEqual(reserve_odk_request_slot(connection_id, max_wait_seconds=0), 0)

    def test_lock_acquisition_time_reduces_pacing_budget(self):
        conn = self._create_connection()
        key = "ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS"
        original = self.app.config[key]
        self.app.config[key] = 10.0
        self.addCleanup(self.app.config.__setitem__, key, original)
        reserve_odk_request_slot(conn.connection_id)
        before = snapshot_connection_guard_state(conn.connection_id)
        self.assertIsNotNone(before)

        with patch(
            "app.services.odk_connection_guard_service.time",
            monotonic=Mock(side_effect=[0.0, 4.0]),
        ):
            with self.assertRaises(OdkRequestSlotBusyError):
                reserve_odk_request_slot(conn.connection_id, max_wait_seconds=12.0)

        after = snapshot_connection_guard_state(conn.connection_id)
        self.assertIsNotNone(after)
        self.assertEqual(before.last_request_started_at, after.last_request_started_at)

    def test_bounded_call_fails_on_locked_table_without_reserving(self):
        conn = self._create_connection()
        connection_id = conn.connection_id
        db.session.rollback()
        key = "ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS"
        original = self.app.config[key]
        self.app.config[key] = 0.25
        self.addCleanup(self.app.config.__setitem__, key, original)
        before = snapshot_connection_guard_state(connection_id)
        self.assertIsNotNone(before)
        calls = []

        with db.engine.begin() as locker:
            locker.execute(sa.select(sa.func.set_config("lock_timeout", "2s", True)))
            locker.execute(sa.text(
                "LOCK TABLE mas_odk_connections IN ACCESS EXCLUSIVE MODE"
            ))
            with self.assertRaises(OdkRequestSlotBusyError):
                guarded_odk_call(
                    lambda: calls.append(True),
                    connection_id=connection_id,
                    max_wait_seconds=0.1,
                )

        after = snapshot_connection_guard_state(connection_id)
        self.assertIsNotNone(after)
        self.assertEqual(before.last_request_started_at, after.last_request_started_at)
        self.assertEqual(calls, [])
        self.assertEqual(reserve_odk_request_slot(connection_id, max_wait_seconds=0), 0)
