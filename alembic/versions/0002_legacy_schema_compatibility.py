"""Bring legacy POC databases up to the current survey schema.

Revision ID: 0002_legacy_compatibility
Revises: 0001_initial_schema
"""
import secrets
from alembic import op
import sqlalchemy as sa
from sqlalchemy import inspect

revision = "0002_legacy_compatibility"
down_revision = "0001_initial_schema"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = inspect(bind)
    tables = set(inspector.get_table_names())

    if "surveys" in tables:
        columns = {column["name"] for column in inspector.get_columns("surveys")}
        if "public_token" not in columns:
            op.add_column("surveys", sa.Column("public_token", sa.String(length=64), nullable=True))
            connection = op.get_bind()
            rows = connection.execute(sa.text("SELECT id FROM surveys WHERE public_token IS NULL")).fetchall()
            for row in rows:
                connection.execute(
                    sa.text("UPDATE surveys SET public_token = :token WHERE id = :id"),
                    {"token": secrets.token_urlsafe(32), "id": row.id},
                )
            op.alter_column("surveys", "public_token", nullable=False)
            op.create_unique_constraint("uq_surveys_public_token", "surveys", ["public_token"])
            op.create_index("ix_surveys_public_token", "surveys", ["public_token"], unique=True)
        if "created_at" not in columns:
            op.add_column("surveys", sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()))
        if "updated_at" not in columns:
            op.add_column("surveys", sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()))

    if "survey_sections" not in tables:
        op.create_table(
            "survey_sections",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("survey_id", sa.Integer(), sa.ForeignKey("surveys.id", ondelete="CASCADE"), nullable=False),
            sa.Column("title", sa.String(length=255), nullable=False),
            sa.Column("description", sa.Text(), nullable=False, server_default=""),
            sa.Column("position", sa.Integer(), nullable=False, server_default="0"),
        )
        op.create_index("ix_survey_sections_survey_id", "survey_sections", ["survey_id"])
    if "responses" not in tables:
        op.create_table(
            "responses",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("survey_id", sa.Integer(), sa.ForeignKey("surveys.id", ondelete="CASCADE"), nullable=False),
            sa.Column("status", sa.String(length=30), nullable=False, server_default="COMPLETED"),
            sa.Column("session_token", sa.String(length=128), nullable=True),
            sa.Column("started_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
            sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        )
        op.create_index("ix_responses_survey_id", "responses", ["survey_id"])
        op.create_index("ix_responses_status", "responses", ["status"])
        op.create_index("ix_responses_session_token", "responses", ["session_token"])
    if "response_answers" not in tables:
        op.create_table(
            "response_answers",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("response_id", sa.Integer(), sa.ForeignKey("responses.id", ondelete="CASCADE"), nullable=False),
            sa.Column("question_id", sa.Integer(), sa.ForeignKey("questions.id", ondelete="CASCADE"), nullable=False),
            sa.Column("value", sa.Text(), nullable=False, server_default=""),
        )
        op.create_index("ix_response_answers_response_id", "response_answers", ["response_id"])
        op.create_index("ix_response_answers_question_id", "response_answers", ["question_id"])
    if "audit_logs" not in tables:
        op.create_table(
            "audit_logs",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("survey_id", sa.Integer(), sa.ForeignKey("surveys.id", ondelete="CASCADE"), nullable=False),
            sa.Column("action", sa.String(length=50), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        )
        op.create_index("ix_audit_logs_survey_id", "audit_logs", ["survey_id"])


def downgrade() -> None:
    # Legacy data should not be removed automatically during downgrade.
    pass
