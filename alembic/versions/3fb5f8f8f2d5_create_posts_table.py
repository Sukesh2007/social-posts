"""create posts table

Revision ID: 3fb5f8f8f2d5
Revises: 
Create Date: 2026-06-18 15:35:18.144413

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '3fb5f8f8f2d5'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('posts', sa.Column('id', sa.Integer(), nullable=False),
                    sa.Column('title', sa.String(), nullable=False),
                    sa.Column('content', sa.String(), nullable=False),
                    sa.PrimaryKeyConstraint('id'))
    pass


def downgrade() -> None:
    sa.drop_table('posts')
    pass
