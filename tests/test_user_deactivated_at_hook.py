"""ORM hook ``_stamp_deactivation`` keeps ``VaUsers.user_deactivated_at`` in
step with ``user_status`` (app/models/va_users.py)."""
from app import db
from app.models import VaStatuses
from tests.base import BaseTestCase


class UserDeactivatedAtHookTests(BaseTestCase):
    def _user(self, email):
        user = self._make_user(email, "HookUser123")
        db.session.commit()
        self.assertIsNone(user.user_deactivated_at)
        return user

    def test_deactivating_stamps_timezone_aware_timestamp(self):
        user = self._user("hook.stamp@test.local")
        user.user_status = VaStatuses.deactive
        db.session.commit()
        db.session.refresh(user)
        self.assertIsNotNone(user.user_deactivated_at)
        self.assertIsNotNone(user.user_deactivated_at.tzinfo)

    def test_resaving_deactive_keeps_original_timestamp(self):
        user = self._user("hook.keep@test.local")
        user.user_status = VaStatuses.deactive
        db.session.commit()
        db.session.refresh(user)
        stamped = user.user_deactivated_at
        self.assertIsNotNone(stamped)
        user.name = "Renamed"
        db.session.commit()
        db.session.refresh(user)
        self.assertEqual(user.name, "Renamed")
        self.assertEqual(user.user_deactivated_at, stamped)

    def test_reactivating_clears_timestamp(self):
        user = self._user("hook.clear@test.local")
        user.user_status = VaStatuses.deactive
        db.session.commit()
        db.session.refresh(user)
        self.assertIsNotNone(user.user_deactivated_at)
        user.user_status = VaStatuses.active
        db.session.commit()
        db.session.refresh(user)
        self.assertIsNone(user.user_deactivated_at)

    def test_insert_as_deactive_stamps_on_insert(self):
        user = self._make_user("hook.insert@test.local", "HookUser123")
        user.user_status = VaStatuses.deactive
        db.session.commit()
        db.session.refresh(user)
        self.assertIsNotNone(user.user_deactivated_at)
        self.assertIsNotNone(user.user_deactivated_at.tzinfo)
