import logging
from app.db.connection import get_cursor

logger = logging.getLogger(__name__)


class Specialist:
    def __init__(self, id, full_name, specialization,
                 is_available=True, created_at=None):
        self.id = id
        self.full_name = full_name
        self.specialization = specialization
        self.is_available = is_available
        self.created_at = created_at

    def __repr__(self):
        return f"<Specialist id={self.id} name={self.full_name}>"


class SpecialistDAO:
    @staticmethod
    def get_all():
        try:
            cursor = get_cursor()
            cursor.execute(
                "SELECT * FROM specialists ORDER BY full_name"
            )
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"SpecialistDAO.get_all error: {e}")
            raise

    @staticmethod
    def get_available():
        try:
            cursor = get_cursor()
            cursor.execute(
                "SELECT * FROM specialists WHERE is_available = TRUE ORDER BY full_name"
            )
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"SpecialistDAO.get_available error: {e}")
            raise

    @staticmethod
    def get_by_id(specialist_id: int):
        try:
            cursor = get_cursor()
            cursor.execute(
                "SELECT * FROM specialists WHERE id = %s",
                (specialist_id,)
            )
            return cursor.fetchone()
        except Exception as e:
            logger.error(f"SpecialistDAO.get_by_id error: {e}")
            raise