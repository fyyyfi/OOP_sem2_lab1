import unittest
from app.models.user import User


class TestUserModel(unittest.TestCase):
    def test_user_creation(self):
        """Перевірка створення об'єкта користувача та доступу до публічних полів"""
        user = User(
            id=1,
            username="test_user",
            password="hashed_password",
            role="manager",
            full_name="Test User"
        )

        self.assertEqual(user.id, 1)
        self.assertEqual(user.username, "test_user")
        self.assertEqual(user.role, "manager")
        self.assertEqual(user.full_name, "Test User")

    def test_password_encapsulation(self):
        """Перевірка інкапсуляції: приватне поле пароля не повинно бути доступним напряму"""
        user = User(
            id=1,
            username="test_user",
            password="secret_password",
            role="manager",
            full_name="Test User"
        )

        with self.assertRaises(AttributeError):
            _ = user.__password


if __name__ == "__main__":
    unittest.main()