from app.db.database import get_cursor


class ConversationRepository:

    def create(self):
        with get_cursor() as cur:
            cur.execute("""
                INSERT INTO conversations
                DEFAULT VALUES
                RETURNING *;
            """)

            return cur.fetchone()

    def get(self, conversation_id: int):
        with get_cursor() as cur:
            cur.execute("""
                SELECT *
                FROM conversations
                WHERE id = %s;
            """, (conversation_id,))

            return cur.fetchone()

    def get_all(self):
        with get_cursor() as cur:
            cur.execute("""
                SELECT *
                FROM conversations
                ORDER BY created_at DESC;
            """)

            return cur.fetchall()

    def delete(self, conversation_id: int):
        with get_cursor() as cur:
            cur.execute("""
                DELETE FROM conversations
                WHERE id = %s;
            """, (conversation_id,))