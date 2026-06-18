import unittest
from app.core.session import SessionManager

class TestSessionManager(unittest.TestCase):
    def setUp(self):
        # Очищуємо словник сесій перед кожним тестом для ізоляції
        SessionManager._sessions = {}

    def test_create_session(self):
        """Перевірка успішного створення сесії"""
        session_id = SessionManager.create_session(user_id=1, username="admin")
        
        self.assertIsInstance(session_id, str)
        self.assertIn(session_id, SessionManager._sessions)

    def test_get_session(self):
        """Перевірка отримання даних з існуючої сесії"""
        session_id = SessionManager.create_session(user_id=42)
        session_data = SessionManager.get_session(session_id)
        
        self.assertIsNotNone(session_data)
        self.assertEqual(session_data.get('user_id'), 42)

    def test_get_invalid_session(self):
        """Перевірка отримання даних за недійсним ідентифікатором"""
        session_data = SessionManager.get_session("invalid-uuid-1234")
        self.assertIsNone(session_data)

    def test_destroy_session(self):
        """Перевірка видалення сесії"""
        session_id = SessionManager.create_session(user_id=10)
        SessionManager.destroy_session(session_id)
        
        session_data = SessionManager.get_session(session_id)
        self.assertIsNone(session_data)