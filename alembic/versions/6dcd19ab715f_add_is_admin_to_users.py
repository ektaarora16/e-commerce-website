"""add is_admin to users

Revision ID: 6dcd19ab715f
Revises: d5aac16ff08c
Create Date: 2025-10-20 13:38:12.642086

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6dcd19ab715f'
down_revision: Union[str, Sequence[str], None] = 'd5aac16ff08c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
