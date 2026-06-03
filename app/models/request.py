from app.models.base import BaseDAO
import logging
from app.db.connection import get_cursor

logger = logging.getLogger(__name__)


class Request:
    def __init__(self, id, tenant_id, work_type, work_volume,
                 preferred_time, status='pending', created_at=None):
        self.id = id
        self.tenant_id = tenant_id
        self.work_type = work_type
        self.work_volume = work_volume
        self.preferred_time = preferred_time
        self._status = status  # інкапсуляція через _
        self.created_at = created_at

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = ('pending', 'assigned', 'done')
        if value not in allowed:
            raise ValueError(f"Status must be one of {allowed}")
        self._status = value

    def __repr__(self):
        return f"<Request id={self.id} type={self.work_type} status={self._status}>"


class RequestDAO(BaseDAO):
    def get_all(self):
        try:
            cursor = get_cursor()
            cursor.execute("""
                SELECT r.*, u.full_name as tenant_name
                FROM requests r
                JOIN users u ON r.tenant_id = u.id
                ORDER BY r.created_at DESC
            """)
            self.log_operation("get_all")
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"RequestDAO.get_all error: {e}")
            raise

    def get_by_id(self, id: int):
        try:
            cursor = get_cursor()
            cursor.execute("""
                SELECT r.*, u.full_name as tenant_name
                FROM requests r
                JOIN users u ON r.tenant_id = u.id
                WHERE r.id = %s
            """, (id,))
            self.log_operation("get_by_id", f"id={id}")
            return cursor.fetchone()
        except Exception as e:
            logger.error(f"RequestDAO.get_by_id error: {e}")
            raise

    def get_by_tenant(self, tenant_id: int):
        try:
            cursor = get_cursor()
            cursor.execute("""
                SELECT * FROM requests
                WHERE tenant_id = %s
                ORDER BY created_at DESC
            """, (tenant_id,))
            self.log_operation("get_by_tenant", f"tenant_id={tenant_id}")
            return cursor.fetchall()
        except Exception as e:
            logger.error(f"RequestDAO.get_by_tenant error: {e}")
            raise

    def create(self, tenant_id: int, work_type: str,
               work_volume: str, preferred_time: str):
        try:
            cursor = get_cursor()
            cursor.execute("""
                INSERT INTO requests (tenant_id, work_type, work_volume, preferred_time)
                VALUES (%s, %s, %s, %s)
                RETURNING id
            """, (tenant_id, work_type, work_volume, preferred_time))
            self.log_operation("create", f"tenant_id={tenant_id}")
            return cursor.fetchone()['id']
        except Exception as e:
            logger.error(f"RequestDAO.create error: {e}")
            raise

    def update(self, request_id: int, work_type: str,
               work_volume: str, preferred_time: str):
        try:
            cursor = get_cursor()
            cursor.execute("""
                UPDATE requests
                SET work_type = %s, work_volume = %s, preferred_time = %s
                WHERE id = %s
            """, (work_type, work_volume, preferred_time, request_id))
            self.log_operation("update", f"id={request_id}")
        except Exception as e:
            logger.error(f"RequestDAO.update error: {e}")
            raise

    def update_status(self, request_id: int, status: str):
        try:
            cursor = get_cursor()
            cursor.execute(
                "UPDATE requests SET status = %s WHERE id = %s",
                (status, request_id)
            )
            self.log_operation("update_status", f"id={request_id} status={status}")
        except Exception as e:
            logger.error(f"RequestDAO.update_status error: {e}")
            raise

    def delete(self, request_id: int):
        try:
            cursor = get_cursor()
            cursor.execute("DELETE FROM requests WHERE id = %s", (request_id,))
            self.log_operation("delete", f"id={request_id}")
        except Exception as e:
            logger.error(f"RequestDAO.delete error: {e}")
            raise