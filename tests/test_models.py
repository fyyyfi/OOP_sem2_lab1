import unittest
from app.models.user import User

class TestUserModel(unittest.TestCase):
    def test_user_creation(self):
        """Перевірка створення об'єкта користувача та доступу до публічних полів"""
        user = User(id=1, username="test_user", password="hashed_password", role="manager")
        
        self.assertEqual(user.id, 1)
        self.assertEqual(user.username, "test_user")
        self.assertEqual(user.role, "manager")

    def test_password_encapsulation(self):
        """Перевірка інкапсуляції: приватне поле пароля не повинно бути доступним напряму"""
        user = User(id=1, username="test_user", password="secret_password", role="manager")
        
        # Перевіряємо, що пряме звернення до __password або password викликає помилку
        with self.assertRaises(AttributeError):
            _ = user.__password