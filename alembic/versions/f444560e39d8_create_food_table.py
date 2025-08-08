"""create food table

Revision ID: f444560e39d8
Revises: 
Create Date: 2025-08-05 13:13:47.285555

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f444560e39d8'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('food', sa.Column('id', sa.INTEGER(), nullable=False, primary_key=True),
                    sa.Column('name', sa.String(), nullable=False))
    pass

def downgrade() -> None:
    op.drop_table('food')
    pass
