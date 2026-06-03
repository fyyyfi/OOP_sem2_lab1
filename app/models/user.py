from app.models.base import BaseDAO
import logging
from app.db.connection import get_cursor

logger = logging.getLogger(__name__)


class User:
    def __init__(self, id, username, password, role, full_name, created_at=None):
        self.id = id
        self.username = username
        self.__password = password  # інкапсуляція — приватне поле
        self.role = role
        self.full_name = full_name
        self.created_at = created_at

    def check_password(self, password: str) -> bool:
        """Інкапсуляція — пароль перевіряється через метод"""
        return self.__password == password

    def get_password(self) -> str:
        return self.__password

    def __repr__(self):
        return f"<User id={self.id} username={self.username} role={self.role}>"


class UserDAO(BaseDAO):
    def get_all(self):
        try:
            cursor = get_cursor()
            cursor.execute("SELECT * FROM users ORDER BY created_at DESC")
            self.log_operation("get_all")
            return [User(**row) for row in cursor.fetchall()]
        except Exception as e:
            logger.error(f"UserDAO.get_all error: {e}")
            raise

    def get_by_id(self, id: int):
        try:
            cursor = get_cursor()
            cursor.execute("SELECT * FROM users WHERE id = %s", (id,))
            self.log_operation("get_by_id", f"id={id}")
            row = cursor.fetchone()
            return User(**row) if row else None
        except Exception as e:
            logger.error(f"UserDAO.get_by_id error: {e}")
            raise

    def find_by_username(self, username: str):
        try:
            cursor = get_cursor()
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            self.log_operation("find_by_username", f"username={username}")
            row = cursor.fetchone()
            return User(**row) if row else None
        except Exception as e:
            logger.error(f"UserDAO.find_by_username error: {e}")
            raise