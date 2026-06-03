from abc import ABC, abstractmethod
import logging

logger = logging.getLogger(__name__)


class BaseDAO(ABC):
    """
    Абстрактний базовий клас для всіх DAO.
    Реалізує поліморфізм через абстрактні методи.
    """

    @abstractmethod
    def get_all(self):
        """Отримати всі записи"""
        pass

    @abstractmethod
    def get_by_id(self, id: int):
        """Отримати запис за ID"""
        pass

    def log_operation(self, operation: str, details: str = ''):
        """Спільний метод логування для всіх DAO — інкапсуляція"""
        logger.info(f"[{self.__class__.__name__}] {operation} {details}")