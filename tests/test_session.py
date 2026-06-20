import unittest

import app.core.session as session


class TestSessionFunctions(unittest.TestCase):
    def setUp(self):
        session._sessions.clear()

    def test_create_session(self):
        user_data = {
            "user_id": 1,
            "username": "admin",
            "role": "dispatcher",
        }

        session_id = session.create_session(user_data)

        self.assertIsInstance(session_id, str)
        self.assertIn(session_id, session._sessions)
        self.assertEqual(session._sessions[session_id], user_data)

    def test_get_session(self):
        session_id = session.create_session({"user_id": 42, "username": "test"})

        session_data = session.get_session(session_id)

        self.assertIsNotNone(session_data)
        self.assertEqual(session_data["user_id"], 42)
        self.assertEqual(session_data["username"], "test")

    def test_get_invalid_session(self):
        session_data = session.get_session("invalid-uuid-1234")

        self.assertIsNone(session_data)

    def test_delete_session(self):
        session_id = session.create_session({"user_id": 10})

        session.delete_session(session_id)

        session_data = session.get_session(session_id)
        self.assertIsNone(session_data)

    def test_get_session_id_from_cookie(self):
        cookie_header = "theme=dark; session_id=abc123; csrftoken=xyz"
        session_id = session.get_session_id_from_cookie(cookie_header)

        self.assertEqual(session_id, "abc123")

    def test_get_session_id_from_empty_cookie(self):
        session_id = session.get_session_id_from_cookie(None)

        self.assertIsNone(session_id)

    def test_get_session_id_from_cookie_without_session(self):
        cookie_header = "theme=dark; csrftoken=xyz"
        session_id = session.get_session_id_from_cookie(cookie_header)

        self.assertIsNone(session_id)


if __name__ == "__main__":
    unittest.main()