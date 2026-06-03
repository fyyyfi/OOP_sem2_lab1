import uuid
import logging

logger = logging.getLogger(__name__)

# Сесії зберігаються в пам'яті: { session_id: { user_id, username, role } }
_sessions = {}


def create_session(user_data: dict) -> str:
    session_id = str(uuid.uuid4())
    _sessions[session_id] = user_data
    logger.info(f"Session created for user: {user_data.get('username')}")
    return session_id


def get_session(session_id: str) -> dict | None:
    return _sessions.get(session_id)


def delete_session(session_id: str):
    if session_id in _sessions:
        del _sessions[session_id]
        logger.info(f"Session deleted: {session_id}")


def get_session_id_from_cookie(cookie_header: str) -> str | None:
    if not cookie_header:
        return None
    for part in cookie_header.split(';'):
        part = part.strip()
        if part.startswith('session_id='):
            return part[len('session_id='):]
    return None