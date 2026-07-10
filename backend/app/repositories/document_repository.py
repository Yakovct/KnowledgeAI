from app.db.database import get_cursor


class DocumentRepository:

    def create(
        self,
        filename: str,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                INSERT INTO documents
                (
                    filename,
                    status
                )
                VALUES
                (
                    %s,
                    %s
                )
                RETURNING *;
                """,
                (
                    filename,
                    "processing",
                ),
            )

            return cur.fetchone()

    def get(
        self,
        document_id: int,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM documents
                WHERE id = %s;
                """,
                (document_id,),
            )

            return cur.fetchone()

    def get_all(self):
        with get_cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM documents
                ORDER BY uploaded_at DESC;
                """
            )

            return cur.fetchall()

    def update_status(
        self,
        document_id: int,
        status: str,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                UPDATE documents
                SET status = %s
                WHERE id = %s;
                """,
                (
                    status,
                    document_id,
                ),
            )

    def delete(
        self,
        document_id: int,
    ):
        with get_cursor() as cur:
            cur.execute(
                """
                DELETE FROM documents
                WHERE id = %s;
                """,
                (document_id,),
            )