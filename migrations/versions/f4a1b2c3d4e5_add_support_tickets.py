"""add support tickets

Revision ID: f4a1b2c3d4e5
Revises: 91f3d4c82a10
Create Date: 2026-12-02 21:27:55

"""
from alembic import op
import sqlalchemy as sa


revision = "f4a1b2c3d4e5"
down_revision = "91f3d4c82a10"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "support_ticket",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("ticket_id", sa.String(length=12), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("contact", sa.String(length=200), nullable=False),
        sa.Column("subject", sa.String(length=150), nullable=False),
        sa.Column("category", sa.String(length=100), nullable=False),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("response", sa.Text(), nullable=True),
        sa.Column("resolved_at", sa.DateTime(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("ticket_id"),
    )


def downgrade():
    op.drop_table("support_ticket")
