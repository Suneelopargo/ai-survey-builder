"""Add admin survey assignments for respondents.

Revision ID: 0005_survey_assignments
Revises: 0004_response_user
"""
from alembic import op
import sqlalchemy as sa

revision = "0005_survey_assignments"
down_revision = "0004_response_user"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "survey_assignments",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("survey_id", sa.Integer(), nullable=False),
        sa.Column("assigned_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["survey_id"], ["surveys.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("user_id", "survey_id", name="uq_survey_assignments_user_survey"),
    )
    op.create_index("ix_survey_assignments_user_id", "survey_assignments", ["user_id"])
    op.create_index("ix_survey_assignments_survey_id", "survey_assignments", ["survey_id"])


def downgrade() -> None:
    op.drop_index("ix_survey_assignments_survey_id", table_name="survey_assignments")
    op.drop_index("ix_survey_assignments_user_id", table_name="survey_assignments")
    op.drop_table("survey_assignments")
