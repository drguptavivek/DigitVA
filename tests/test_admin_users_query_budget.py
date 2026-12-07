"""``GET /admin/api/users`` sends the same number of statements however many
users it returns (it once asked ``is_admin`` per user: one query each)."""
from app import db
from tests.base import BaseTestCase
from tests.query_counter import count_statements


class AdminUsersQueryBudgetTests(BaseTestCase):
    def _users(self, master):
        self._login(str(self.base_admin_user.user_id))
        with count_statements() as statements:
            response = self.client.get("/admin/api/users", query_string={"master": "1"} if master else {})
        self.assertEqual(response.status_code, 200, response.get_json())
        return response.get_json()["users"], len(statements)

    def test_statement_count_does_not_grow_with_users(self):
        for master in (True, False):
            _, few = self._users(master)
            for i in range(6):
                self._make_user(f"budget{i}.{master}@test.local", "BudgetPass123")
            db.session.commit()
            users, many = self._users(master)
            self.assertGreaterEqual(len(users), 6)  # the subject is present
            self.assertEqual(many, few, f"master={master}")

    def test_row_shape_and_admin_flag_unchanged(self):
        users, _ = self._users(True)
        admin = next(u for u in users if u["user_id"] == str(self.base_admin_user.user_id))
        self.assertIs(admin["is_admin"], True)
        self.assertEqual(
            set(admin),
            {"user_id", "email", "name", "job_title", "status", "email_verified", "mobile_only",
             "mobile_verified", "phone", "landing_page", "languages", "is_admin",
             "year_of_birth", "sex"},
        )
        plain = next(u for u in users if u["user_id"] != str(self.base_admin_user.user_id))
        self.assertIs(plain["is_admin"], False)
