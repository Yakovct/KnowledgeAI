"""add status to documents

Revision ID: 794c1d4408c1
Revises: d9505cbf8080
Create Date: 2026-07-06 00:51:23.006212

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '794c1d4408c1'
down_revision: Union[str, Sequence[str], None] = 'd9505cbf8080'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.execute("""
        ALTER TABLE documents
        ADD COLUMN status TEXT NOT NULL DEFAULT 'processing';
    """)


def downgrade():
    op.execute("""
        ALTER TABLE documents
        DROP COLUMN status;
    """)