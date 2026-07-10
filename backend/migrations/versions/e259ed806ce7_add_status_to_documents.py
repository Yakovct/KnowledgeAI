"""add status to documents

Revision ID: e259ed806ce7
Revises: 794c1d4408c1
Create Date: 2026-07-06 00:52:17.382314

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e259ed806ce7'
down_revision: Union[str, Sequence[str], None] = '794c1d4408c1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
