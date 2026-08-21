"""Add complete normalized EnrollNow database foundation.

Revision ID: 0006_enrollnow_core_schema
Revises: 0005_survey_assignments
"""
from alembic import op
import sqlalchemy as sa

revision = "0006_enrollnow_core_schema"
down_revision = "0005_survey_assignments"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # 1. Organizations & Sites
    op.create_table(
        "organizations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("code", sa.String(50), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_organizations_code", "organizations", ["code"], unique=True)

    op.create_table(
        "sites",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("organization_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("code", sa.String(50), nullable=False),
        sa.Column("time_zone", sa.String(50), nullable=False, server_default="UTC"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["organization_id"], ["organizations.id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_sites_code", "sites", ["code"], unique=True)
    op.create_index("ix_sites_organization_id", "sites", ["organization_id"])

    # 2. Studies & Protocols
    op.create_table(
        "studies",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("short_name", sa.String(100), nullable=False),
        sa.Column("full_name", sa.String(255), nullable=True),
        sa.Column("irb_number", sa.String(100), nullable=True),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("header_url", sa.String(500), nullable=True),
        sa.Column("header_url_label", sa.String(255), nullable=True),
        sa.Column("status", sa.String(30), nullable=False, server_default="ACTIVE"),
        sa.Column("target_sample_size", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("recruitment_start_date", sa.Date(), nullable=True),
        sa.Column("recruitment_end_date", sa.Date(), nullable=True),
        sa.Column("multi_study_participation_allowed", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("calendar_type", sa.String(50), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_studies_short_name", "studies", ["short_name"], unique=True)
    op.create_index("ix_studies_status", "studies", ["status"])
    op.create_index("ix_studies_irb_number", "studies", ["irb_number"])

    op.create_table(
        "study_sites",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("site_id", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(30), nullable=False, server_default="ACTIVE"),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["site_id"], ["sites.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("study_id", "site_id", name="uq_study_sites_study_site"),
    )
    op.create_index("ix_study_sites_study_id", "study_sites", ["study_id"])
    op.create_index("ix_study_sites_site_id", "study_sites", ["site_id"])

    op.create_table(
        "study_users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("role", sa.String(50), nullable=False, server_default="STUDY_STAFF"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("study_id", "user_id", name="uq_study_users_study_user"),
    )
    op.create_index("ix_study_users_study_id", "study_users", ["study_id"])
    op.create_index("ix_study_users_user_id", "study_users", ["user_id"])

    # 3. Documents
    op.create_table(
        "documents",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("file_name", sa.String(255), nullable=False),
        sa.Column("storage_key", sa.String(255), nullable=False),
        sa.Column("content_type", sa.String(100), nullable=False),
        sa.Column("file_size_bytes", sa.BigInteger(), nullable=False),
        sa.Column("checksum_sha256", sa.String(64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_documents_storage_key", "documents", ["storage_key"], unique=True)

    # 4. Participant Statuses & Custom Variables & Criteria & Relationships
    op.create_table(
        "participant_statuses",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("category", sa.String(30), nullable=False, server_default="POTENTIAL"),
        sa.Column("is_active_in_study", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_default", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("display_order", sa.Integer(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("study_id", "name", name="uq_participant_statuses_study_name"),
        sa.UniqueConstraint("id", "study_id", name="uq_participant_statuses_id_study"),
    )
    op.create_index("ix_participant_statuses_study_id", "participant_statuses", ["study_id"])

    op.create_table(
        "study_custom_variables",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("data_type", sa.String(50), nullable=False, server_default="SINGLE_SELECT"),
        sa.Column("is_global", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_consent", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_blind", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("options_json", sa.Text(), nullable=False, server_default="[]"),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("study_id", "name", name="uq_study_custom_variables_study_name"),
        sa.UniqueConstraint("id", "study_id", name="uq_study_custom_variables_id_study"),
    )
    op.create_index("ix_study_custom_variables_study_id", "study_custom_variables", ["study_id"])

    op.create_table(
        "study_recruitment_criteria",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("criterion_type", sa.String(50), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("sample_size", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("min_age", sa.Integer(), nullable=True),
        sa.Column("max_age", sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_study_recruitment_criteria_study_id", "study_recruitment_criteria", ["study_id"])

    op.create_table(
        "study_contact_relationships",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("is_default", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("study_id", "name", name="uq_study_contact_relationships_study_name"),
    )
    op.create_index("ix_study_contact_relationships_study_id", "study_contact_relationships", ["study_id"])

    # 5. Study Events & Task Groups & Comms Templates & Reports
    op.create_table(
        "study_events",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(100), nullable=False),
        sa.Column("duration_minutes", sa.Integer(), nullable=False, server_default="30"),
        sa.Column("relative_to_event_id", sa.Integer(), nullable=True),
        sa.Column("display_order", sa.Integer(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["relative_to_event_id"], ["study_events.id"], ondelete="SET NULL"),
        sa.UniqueConstraint("id", "study_id", name="uq_study_events_id_study"),
    )
    op.create_index("ix_study_events_study_id", "study_events", ["study_id"])

    op.create_table(
        "bulk_task_groups",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("trigger_event_id", sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["trigger_event_id"], ["study_events.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_bulk_task_groups_study_id", "bulk_task_groups", ["study_id"])

    op.create_table(
        "communication_templates",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("channel", sa.String(20), nullable=False, server_default="EMAIL"),
        sa.Column("subject", sa.String(255), nullable=True),
        sa.Column("body_template", sa.Text(), nullable=False, server_default=""),
        sa.Column("trigger_event_id", sa.Integer(), nullable=True),
        sa.Column("days_after_event", sa.Integer(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["trigger_event_id"], ["study_events.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_communication_templates_study_id", "communication_templates", ["study_id"])

    op.create_table(
        "report_definitions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=True),
        sa.Column("created_by_user_id", sa.Integer(), nullable=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("measure", sa.String(100), nullable=False, server_default="PARTICIPANT_COUNT"),
        sa.Column("dimensions_json", sa.Text(), nullable=False, server_default="[]"),
        sa.Column("filters_json", sa.Text(), nullable=False, server_default="[]"),
        sa.Column("sort_json", sa.Text(), nullable=False, server_default="{}"),
        sa.Column("is_pivot", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["created_by_user_id"], ["users.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_report_definitions_study_id", "report_definitions", ["study_id"])

    # 6. Participants Registry & Enrollment
    op.create_table(
        "participants",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("first_name", sa.String(100), nullable=False),
        sa.Column("last_name", sa.String(100), nullable=False),
        sa.Column("email", sa.String(255), nullable=True),
        sa.Column("phone", sa.String(50), nullable=True),
        sa.Column("date_of_birth", sa.Date(), nullable=True),
        sa.Column("sex_gender", sa.String(50), nullable=True),
        sa.Column("ethnicity", sa.String(50), nullable=True),
        sa.Column("race", sa.String(50), nullable=True),
        sa.Column("contact_preference", sa.String(50), nullable=True, server_default="EMAIL"),
        sa.Column("availability_status", sa.String(50), nullable=False, server_default="AVAILABLE"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_participants_email", "participants", ["email"], unique=True)
    op.create_index("ix_participants_phone", "participants", ["phone"])
    op.create_index("ix_participants_first_name", "participants", ["first_name"])
    op.create_index("ix_participants_last_name", "participants", ["last_name"])

    op.create_table(
        "participant_studies",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("participant_id", sa.Integer(), nullable=False),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("site_id", sa.Integer(), nullable=True),
        sa.Column("study_participant_id", sa.String(100), nullable=True),
        sa.Column("stage", sa.String(30), nullable=False, server_default="POTENTIAL"),
        sa.Column("status_id", sa.Integer(), nullable=False),
        sa.Column("recruitment_source", sa.String(100), nullable=True),
        sa.Column("enrolled_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("withdrawn_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["participant_id"], ["participants.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["site_id"], ["sites.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["status_id"], ["participant_statuses.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["status_id", "study_id"], ["participant_statuses.id", "participant_statuses.study_id"], name="fk_part_studies_status_study", ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["study_id", "site_id"], ["study_sites.study_id", "study_sites.site_id"], name="fk_part_studies_site_study", ondelete="RESTRICT"),
        sa.UniqueConstraint("study_id", "participant_id", name="uq_participant_studies_study_participant"),
        sa.UniqueConstraint("id", "study_id", name="uq_participant_studies_id_study"),
    )
    op.create_index("ix_participant_studies_participant_id", "participant_studies", ["participant_id"])
    op.create_index("ix_participant_studies_study_id", "participant_studies", ["study_id"])
    op.create_index("ix_participant_studies_site_id", "participant_studies", ["site_id"])
    op.create_index("ix_participant_studies_status_id", "participant_studies", ["status_id"])
    op.create_index("ix_participant_studies_study_participant_id", "participant_studies", ["study_participant_id"])

    # 7. Survey Versions & Question Options
    op.create_table(
        "survey_versions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("survey_id", sa.Integer(), nullable=False),
        sa.Column("version_number", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("definition_json", sa.Text(), nullable=False, server_default="{}"),
        sa.Column("status", sa.String(30), nullable=False, server_default="PUBLISHED"),
        sa.Column("published_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("published_by_user_id", sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(["survey_id"], ["surveys.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["published_by_user_id"], ["users.id"], ondelete="SET NULL"),
        sa.UniqueConstraint("survey_id", "version_number", name="uq_survey_versions_survey_version"),
    )
    op.create_index("ix_survey_versions_survey_id", "survey_versions", ["survey_id"])

    op.create_table(
        "question_options",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("question_id", sa.Integer(), nullable=False),
        sa.Column("label", sa.String(255), nullable=False),
        sa.Column("value", sa.String(255), nullable=False),
        sa.Column("position", sa.Integer(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["question_id"], ["questions.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_question_options_question_id", "question_options", ["question_id"])

    # 8. Participant Variable Values, Contacts, Events, Tasks, Comms Logs, Consents
    op.create_table(
        "participant_variable_values",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("participant_study_id", sa.Integer(), nullable=False),
        sa.Column("custom_variable_id", sa.Integer(), nullable=False),
        sa.Column("response_id", sa.Integer(), nullable=True),
        sa.Column("value", sa.Text(), nullable=False, server_default=""),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["participant_study_id"], ["participant_studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["custom_variable_id"], ["study_custom_variables.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["response_id"], ["responses.id"], ondelete="SET NULL"),
        sa.UniqueConstraint("participant_study_id", "custom_variable_id", name="uq_part_var_study_variable"),
    )
    op.create_index("ix_participant_variable_values_part_study", "participant_variable_values", ["participant_study_id"])
    op.create_index("ix_participant_variable_values_cust_var", "participant_variable_values", ["custom_variable_id"])
    op.create_index("ix_participant_variable_values_response_id", "participant_variable_values", ["response_id"])

    op.create_table(
        "participant_contacts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("participant_study_id", sa.Integer(), nullable=False),
        sa.Column("contacted_by_user_id", sa.Integer(), nullable=True),
        sa.Column("contact_type", sa.String(50), nullable=False, server_default="Phone Call"),
        sa.Column("contact_datetime", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("method", sa.String(50), nullable=True),
        sa.Column("spoke_to", sa.String(100), nullable=True),
        sa.Column("regarding", sa.String(255), nullable=True),
        sa.Column("outcome", sa.String(100), nullable=True),
        sa.Column("comments", sa.Text(), nullable=False, server_default=""),
        sa.Column("status", sa.String(50), nullable=False, server_default="COMPLETED"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["participant_study_id"], ["participant_studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["contacted_by_user_id"], ["users.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_participant_contacts_part_study", "participant_contacts", ["participant_study_id"])
    op.create_index("ix_participant_contacts_user", "participant_contacts", ["contacted_by_user_id"])

    op.create_table(
        "participant_events",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("participant_study_id", sa.Integer(), nullable=False),
        sa.Column("study_event_id", sa.Integer(), nullable=False),
        sa.Column("scheduled_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("status", sa.String(30), nullable=False, server_default="SCHEDULED"),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["participant_study_id"], ["participant_studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["study_event_id"], ["study_events.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_participant_events_part_study", "participant_events", ["participant_study_id"])
    op.create_index("ix_participant_events_study_event", "participant_events", ["study_event_id"])
    op.create_index("ix_participant_events_scheduled_at", "participant_events", ["scheduled_at"])

    op.create_table(
        "tasks",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("participant_study_id", sa.Integer(), nullable=True),
        sa.Column("assigned_to_user_id", sa.Integer(), nullable=True),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("status", sa.String(30), nullable=False, server_default="PENDING"),
        sa.Column("due_date", sa.Date(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["participant_study_id"], ["participant_studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["assigned_to_user_id"], ["users.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["participant_study_id", "study_id"], ["participant_studies.id", "participant_studies.study_id"], name="fk_tasks_participant_study_scope", ondelete="CASCADE"),
    )
    op.create_index("ix_tasks_study_id", "tasks", ["study_id"])
    op.create_index("ix_tasks_participant_study_id", "tasks", ["participant_study_id"])
    op.create_index("ix_tasks_assigned_to_user_id", "tasks", ["assigned_to_user_id"])
    op.create_index("ix_tasks_status", "tasks", ["status"])

    op.create_table(
        "communication_logs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("study_id", sa.Integer(), nullable=False),
        sa.Column("participant_id", sa.Integer(), nullable=False),
        sa.Column("template_id", sa.Integer(), nullable=True),
        sa.Column("recipient_address", sa.String(255), nullable=False),
        sa.Column("channel", sa.String(20), nullable=False, server_default="EMAIL"),
        sa.Column("status", sa.String(30), nullable=False, server_default="SENT"),
        sa.Column("sent_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["study_id"], ["studies.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["participant_id"], ["participants.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["template_id"], ["communication_templates.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_communication_logs_study_id", "communication_logs", ["study_id"])
    op.create_index("ix_communication_logs_participant_id", "communication_logs", ["participant_id"])
    op.create_index("ix_communication_logs_sent_at", "communication_logs", ["sent_at"])

    op.create_table(
        "participant_consents",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("participant_study_id", sa.Integer(), nullable=False),
        sa.Column("survey_id", sa.Integer(), nullable=False),
        sa.Column("signature_data", sa.Text(), nullable=False),
        sa.Column("signed_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("counter_signed_by_user_id", sa.Integer(), nullable=True),
        sa.Column("counter_signed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("pdf_document_id", sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(["participant_study_id"], ["participant_studies.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["survey_id"], ["surveys.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["counter_signed_by_user_id"], ["users.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["pdf_document_id"], ["documents.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_participant_consents_part_study", "participant_consents", ["participant_study_id"])
    op.create_index("ix_participant_consents_survey_id", "participant_consents", ["survey_id"])

    # 9. Extend Existing Tables
    # users
    op.add_column("users", sa.Column("organization_id", sa.Integer(), nullable=True))
    op.add_column("users", sa.Column("first_name", sa.String(100), nullable=True))
    op.add_column("users", sa.Column("last_name", sa.String(100), nullable=True))
    op.add_column("users", sa.Column("phone", sa.String(50), nullable=True))
    op.create_foreign_key("fk_users_organization_id", "users", "organizations", ["organization_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_users_organization_id", "users", ["organization_id"])

    # surveys
    op.add_column("surveys", sa.Column("study_id", sa.Integer(), nullable=True))
    op.add_column("surveys", sa.Column("is_global_submission", sa.Boolean(), nullable=False, server_default=sa.false()))
    op.add_column("surveys", sa.Column("trigger_email_notification", sa.Boolean(), nullable=False, server_default=sa.false()))
    op.add_column("surveys", sa.Column("enable_econsent_countersign", sa.Boolean(), nullable=False, server_default=sa.false()))
    op.add_column("surveys", sa.Column("require_recaptcha", sa.Boolean(), nullable=False, server_default=sa.false()))
    op.add_column("surveys", sa.Column("definition_json", sa.Text(), nullable=False, server_default="{}"))
    op.create_foreign_key("fk_surveys_study_id", "surveys", "studies", ["study_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_surveys_study_id", "surveys", ["study_id"])

    # questions
    op.add_column("questions", sa.Column("custom_variable_id", sa.Integer(), nullable=True))
    op.create_foreign_key("fk_questions_custom_variable_id", "questions", "study_custom_variables", ["custom_variable_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_questions_custom_variable_id", "questions", ["custom_variable_id"])

    # logic_rules
    op.add_column("logic_rules", sa.Column("then_action", sa.String(30), nullable=False, server_default="SHOW_QUESTION"))
    op.add_column("logic_rules", sa.Column("then_status_id", sa.Integer(), nullable=True))
    op.alter_column("logic_rules", "then_question_id", nullable=True)
    op.create_foreign_key("fk_logic_rules_if_question_id", "logic_rules", "questions", ["if_question_id"], ["id"], ondelete="CASCADE")
    op.create_foreign_key("fk_logic_rules_then_question_id", "logic_rules", "questions", ["then_question_id"], ["id"], ondelete="CASCADE")
    op.create_foreign_key("fk_logic_rules_then_status_id", "logic_rules", "participant_statuses", ["then_status_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_logic_rules_if_question_id", "logic_rules", ["if_question_id"])

    # responses
    op.add_column("responses", sa.Column("survey_version_id", sa.Integer(), nullable=True))
    op.add_column("responses", sa.Column("study_id", sa.Integer(), nullable=True))
    op.add_column("responses", sa.Column("participant_id", sa.Integer(), nullable=True))
    op.add_column("responses", sa.Column("participant_study_id", sa.Integer(), nullable=True))
    op.add_column("responses", sa.Column("submission_type", sa.String(30), nullable=False, server_default="EXTERNAL"))
    op.create_foreign_key("fk_responses_survey_version_id", "responses", "survey_versions", ["survey_version_id"], ["id"], ondelete="SET NULL")
    op.create_foreign_key("fk_responses_study_id", "responses", "studies", ["study_id"], ["id"], ondelete="SET NULL")
    op.create_foreign_key("fk_responses_participant_id", "responses", "participants", ["participant_id"], ["id"], ondelete="SET NULL")
    op.create_foreign_key("fk_responses_part_study_id", "responses", "participant_studies", ["participant_study_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_responses_survey_version_id", "responses", ["survey_version_id"])
    op.create_index("ix_responses_study_id", "responses", ["study_id"])
    op.create_index("ix_responses_participant_id", "responses", ["participant_id"])
    op.create_index("ix_responses_participant_study_id", "responses", ["participant_study_id"])

    # audit_logs
    op.alter_column("audit_logs", "survey_id", nullable=True)
    op.add_column("audit_logs", sa.Column("study_id", sa.Integer(), nullable=True))
    op.add_column("audit_logs", sa.Column("actor_user_id", sa.Integer(), nullable=True))
    op.add_column("audit_logs", sa.Column("entity_type", sa.String(50), nullable=False, server_default="SURVEY"))
    op.add_column("audit_logs", sa.Column("entity_id", sa.Integer(), nullable=True))
    op.add_column("audit_logs", sa.Column("correlation_id", sa.String(64), nullable=True))
    op.add_column("audit_logs", sa.Column("ip_address", sa.String(45), nullable=True))
    op.add_column("audit_logs", sa.Column("details_json", sa.Text(), nullable=False, server_default="{}"))
    op.create_foreign_key("fk_audit_logs_study_id", "audit_logs", "studies", ["study_id"], ["id"], ondelete="SET NULL")
    op.create_foreign_key("fk_audit_logs_actor_user_id", "audit_logs", "users", ["actor_user_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_audit_logs_study_id", "audit_logs", ["study_id"])
    op.create_index("ix_audit_logs_actor_user_id", "audit_logs", ["actor_user_id"])
    op.create_index("ix_audit_logs_action", "audit_logs", ["action"])
    op.create_index("ix_audit_logs_entity_type", "audit_logs", ["entity_type"])
    op.create_index("ix_audit_logs_entity_id", "audit_logs", ["entity_id"])
    op.create_index("ix_audit_logs_correlation_id", "audit_logs", ["correlation_id"])
    op.create_index("ix_audit_logs_created_at", "audit_logs", ["created_at"])


def downgrade() -> None:
    # Audit logs
    op.drop_index("ix_audit_logs_created_at", table_name="audit_logs")
    op.drop_index("ix_audit_logs_correlation_id", table_name="audit_logs")
    op.drop_index("ix_audit_logs_entity_id", table_name="audit_logs")
    op.drop_index("ix_audit_logs_entity_type", table_name="audit_logs")
    op.drop_index("ix_audit_logs_action", table_name="audit_logs")
    op.drop_index("ix_audit_logs_actor_user_id", table_name="audit_logs")
    op.drop_index("ix_audit_logs_study_id", table_name="audit_logs")
    op.drop_constraint("fk_audit_logs_actor_user_id", "audit_logs", type_="foreignkey")
    op.drop_constraint("fk_audit_logs_study_id", "audit_logs", type_="foreignkey")
    op.drop_column("audit_logs", "details_json")
    op.drop_column("audit_logs", "ip_address")
    op.drop_column("audit_logs", "correlation_id")
    op.drop_column("audit_logs", "entity_id")
    op.drop_column("audit_logs", "entity_type")
    op.drop_column("audit_logs", "actor_user_id")
    op.drop_column("audit_logs", "study_id")
    op.alter_column("audit_logs", "survey_id", nullable=False)

    # Responses
    op.drop_index("ix_responses_participant_study_id", table_name="responses")
    op.drop_index("ix_responses_participant_id", table_name="responses")
    op.drop_index("ix_responses_study_id", table_name="responses")
    op.drop_index("ix_responses_survey_version_id", table_name="responses")
    op.drop_constraint("fk_responses_part_study_id", "responses", type_="foreignkey")
    op.drop_constraint("fk_responses_participant_id", "responses", type_="foreignkey")
    op.drop_constraint("fk_responses_study_id", "responses", type_="foreignkey")
    op.drop_constraint("fk_responses_survey_version_id", "responses", type_="foreignkey")
    op.drop_column("responses", "submission_type")
    op.drop_column("responses", "participant_study_id")
    op.drop_column("responses", "participant_id")
    op.drop_column("responses", "study_id")
    op.drop_column("responses", "survey_version_id")

    # Logic rules
    op.drop_index("ix_logic_rules_if_question_id", table_name="logic_rules")
    op.drop_constraint("fk_logic_rules_then_status_id", "logic_rules", type_="foreignkey")
    op.drop_constraint("fk_logic_rules_then_question_id", "logic_rules", type_="foreignkey")
    op.drop_constraint("fk_logic_rules_if_question_id", "logic_rules", type_="foreignkey")
    op.drop_column("logic_rules", "then_status_id")
    op.drop_column("logic_rules", "then_action")

    # Questions
    op.drop_index("ix_questions_custom_variable_id", table_name="questions")
    op.drop_constraint("fk_questions_custom_variable_id", "questions", type_="foreignkey")
    op.drop_column("questions", "custom_variable_id")

    # Surveys
    op.drop_index("ix_surveys_study_id", table_name="surveys")
    op.drop_constraint("fk_surveys_study_id", "surveys", type_="foreignkey")
    op.drop_column("surveys", "definition_json")
    op.drop_column("surveys", "require_recaptcha")
    op.drop_column("surveys", "enable_econsent_countersign")
    op.drop_column("surveys", "trigger_email_notification")
    op.drop_column("surveys", "is_global_submission")
    op.drop_column("surveys", "study_id")

    # Users
    op.drop_index("ix_users_organization_id", table_name="users")
    op.drop_constraint("fk_users_organization_id", "users", type_="foreignkey")
    op.drop_column("users", "phone")
    op.drop_column("users", "last_name")
    op.drop_column("users", "first_name")
    op.drop_column("users", "organization_id")

    # Drop new tables in reverse dependency order
    op.drop_table("participant_consents")
    op.drop_table("communication_logs")
    op.drop_table("tasks")
    op.drop_table("participant_events")
    op.drop_table("participant_contacts")
    op.drop_table("participant_variable_values")
    op.drop_table("question_options")
    op.drop_table("survey_versions")
    op.drop_table("participant_studies")
    op.drop_table("participants")
    op.drop_table("report_definitions")
    op.drop_table("communication_templates")
    op.drop_table("bulk_task_groups")
    op.drop_table("study_events")
    op.drop_table("study_contact_relationships")
    op.drop_table("study_recruitment_criteria")
    op.drop_table("study_custom_variables")
    op.drop_table("participant_statuses")
    op.drop_table("documents")
    op.drop_table("study_users")
    op.drop_table("study_sites")
    op.drop_table("studies")
    op.drop_table("sites")
    op.drop_table("organizations")
