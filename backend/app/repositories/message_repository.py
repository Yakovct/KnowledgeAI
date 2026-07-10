from app.db.database import get_cursor


class MessageRepository:

    def create(
        self,
        conversation_id: int,
        role: str,
        content: str,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                INSERT INTO messages
                (
                    conversation_id,
                    role,
                    content
                )
                VALUES
                (
                    %s,
                    %s,
                    %s
                )
                RETURNING *;
                """,
                (
                    conversation_id,
                    role,
                    content,
                ),
            )

            return cur.fetchone()

    def get_history(
        self,
        conversation_id: int,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM messages
                WHERE conversation_id = %s
                ORDER BY created_at ASC;
                """,
                (conversation_id,),
            )

            return cur.fetchall()

    def count(
        self,
        conversation_id: int,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                SELECT COUNT(*) AS count
                FROM messages
                WHERE conversation_id = %s;
                """,
                (conversation_id,),
            )

            return cur.fetchone()["count"]

    def delete_for_conversation(
        self,
        conversation_id: int,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                DELETE FROM messages
                WHERE conversation_id = %s;
                """,
                (conversation_id,),
            )