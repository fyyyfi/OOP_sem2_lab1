import psycopg2
import psycopg2.extras
import logging
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import config

logger = logging.getLogger(__name__)


class Database:
    _connection = None

    @classmethod
    def get_connection(cls):
        if cls._connection is None or cls._connection.closed:
            try:
                cls._connection = psycopg2.connect(**config.DB_CONFIG)
                cls._connection.autocommit = True
                logger.info("Database connection established")
            except psycopg2.Error as e:
                logger.error(f"Database connection error: {e}")
                raise
        return cls._connection

    @classmethod
    def close(cls):
        if cls._connection and not cls._connection.closed:
            cls._connection.close()
            logger.info("Database connection closed")


def get_cursor():
    conn = Database.get_connection()
    return conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)