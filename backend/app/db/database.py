from contextlib import contextmanager

from app.db.connection import get_connection


@contextmanager
def get_cursor():
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            yield cursor

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()