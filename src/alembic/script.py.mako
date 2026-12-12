"""Alembic migration template"""
revision = '${rev}'
down_revision = ${down_revision!r}
branch_labels = ${branch_labels!r}
depends_on = ${depends_on!r}

from alembic import op
import sqlalchemy as sa

def upgrade():
    pass

def downgrade():
    pass
