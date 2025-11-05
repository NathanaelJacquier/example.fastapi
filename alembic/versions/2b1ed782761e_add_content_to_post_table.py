"""add content to post table

Revision ID: 2b1ed782761e
Revises: c51f3cab82b5
Create Date: 2025-11-04 14:45:29.029768

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2b1ed782761e'
down_revision: Union[str, Sequence[str], None] = 'c51f3cab82b5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content')
    pass
