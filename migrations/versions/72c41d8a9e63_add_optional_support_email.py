"""add optional support email

Revision ID: 72c41d8a9e63
Revises: f4a1b2c3d4e5
Create Date: 2026-12-03 21:17:25

"""
from alembic import op
import sqlalchemy as sa


revision = "72c41d8a9e63"
down_revision = "f4a1b2c3d4e5"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "support_ticket",
        sa.Column("email", sa.String(length=254), nullable=True),
    )


def downgrade():
    op.drop_column("support_ticket", "email")
