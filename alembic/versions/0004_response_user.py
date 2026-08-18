"""Associate responses with authenticated users.

Revision ID: 0004_response_user
Revises: 0003_users_auth
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy import inspect

revision = "0004_response_user"
down_revision = "0003_users_auth"
branch_labels = None
depends_on = None


def upgrade() -> None:
    inspector = inspect(op.get_bind())
    columns = {column["name"] for column in inspector.get_columns("responses")}
    if "user_id" not in columns:
        op.add_column("responses", sa.Column("user_id", sa.Integer(), nullable=True))
        op.create_foreign_key(
            "fk_responses_user_id_users", "responses", "users", ["user_id"], ["id"], ondelete="SET NULL"
        )
        op.create_index("ix_responses_user_id", "responses", ["user_id"])


def downgrade() -> None:
    op.drop_index("ix_responses_user_id", table_name="responses")
    op.drop_constraint("fk_responses_user_id_users", "responses", type_="foreignkey")
    op.drop_column("responses", "user_id")
