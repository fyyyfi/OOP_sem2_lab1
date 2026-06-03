import logging
from app.db.connection import get_cursor

logger = logging.getLogger(__name__)


class Team:
    def __init__(self, id, name, request_id=None, created_at=None):
        self.id = id
        self.name = name
        self.request_id = request_id
        self.created_at = created_at

    def __repr__(self):
        return f"<Team id={self.id} name={self.name}>"


class TeamDAO:
    @staticmethod
    def get_all():
        try:
            cursor = get_cursor()
            cursor.execute("""
                SELECT t.*, r.work_type as request_work_type
                FROM teams t
                LEFT JOIN requests r ON t.request_id = r.id
                ORDER BY t.created_at DESC
            """)
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"TeamDAO.get_all error: {e}")
            raise

    @staticmethod
    def get_by_id(team_id: int):
        try:
            cursor = get_cursor()
            cursor.execute(
                "SELECT * FROM teams WHERE id = %s",
                (team_id,)
            )
            return cursor.fetchone()
        except Exception as e:
            logger.error(f"TeamDAO.get_by_id error: {e}")
            raise

    @staticmethod
    def create(name: str, request_id: int) -> int:
        try:
            cursor = get_cursor()
            cursor.execute("""
                INSERT INTO teams (name, request_id)
                VALUES (%s, %s)
                RETURNING id
            """, (name, request_id))
            return cursor.fetchone()['id']
        except Exception as e:
            logger.error(f"TeamDAO.create error: {e}")
            raise

    @staticmethod
    def add_specialist(team_id: int, specialist_id: int):
        try:
            cursor = get_cursor()
            cursor.execute("""
                INSERT INTO team_specialists (team_id, specialist_id)
                VALUES (%s, %s)
                ON CONFLICT DO NOTHING
            """, (team_id, specialist_id))
        except Exception as e:
            logger.error(f"TeamDAO.add_specialist error: {e}")
            raise

    @staticmethod
    def get_specialists(team_id: int):
        try:
            cursor = get_cursor()
            cursor.execute("""
                SELECT s.* FROM specialists s
                JOIN team_specialists ts ON s.id = ts.specialist_id
                WHERE ts.team_id = %s
            """, (team_id,))
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"TeamDAO.get_specialists error: {e}")
            raise

    @staticmethod
    def delete(team_id: int):
        try:
            cursor = get_cursor()
            cursor.execute(
                "DELETE FROM teams WHERE id = %s",
                (team_id,)
            )
        except Exception as e:
            logger.error(f"TeamDAO.delete error: {e}")
            raise


class WorkPlanDAO:
    @staticmethod
    def get_all():
        try:
            cursor = get_cursor()
            cursor.execute("""
                SELECT wp.*, t.name as team_name,
                       r.work_type, u.full_name as tenant_name
                FROM work_plans wp
                JOIN teams t ON wp.team_id = t.id
                JOIN requests r ON wp.request_id = r.id
                JOIN users u ON r.tenant_id = u.id
                ORDER BY wp.scheduled_time
            """)
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"WorkPlanDAO.get_all error: {e}")
            raise

    @staticmethod
    def create(team_id: int, request_id: int,
               scheduled_time: str, notes: str) -> int:
        try:
            cursor = get_cursor()
            cursor.execute("""
                INSERT INTO work_plans (team_id, request_id, scheduled_time, notes)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """, (team_id, request_id, scheduled_time, notes))
            return cursor.fetchone()['id']
        except Exception as e:
            logger.error(f"WorkPlanDAO.create error: {e}")
            raise