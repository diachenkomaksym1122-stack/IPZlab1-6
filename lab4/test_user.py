import unittest
from user import User
from admin import Admin

class TestUser(unittest.TestCase):

    def setUp(self):
        self.user = User("Ivan", "Ivanov", "test@mail.com", "ivan", True)

    def test_login_attempts(self):
        self.user.increment_login_attempts()
        self.user.increment_login_attempts()
        self.assertEqual(self.user.login_attempts, 2)

        self.user.reset_login_attempts()
        self.assertEqual(self.user.login_attempts, 0)

    def test_admin_privileges(self):
        admin = Admin("Admin", "User", "admin@mail.com", "admin", True)
        self.assertIn("Allowed to ban users", admin.priv.show_privileges())


if __name__ == "__main__":
    unittest.main()
