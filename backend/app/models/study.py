from datetime import date, datetime
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.organization import Site
    from app.models.user import User
    from app.models.survey import Survey
    from app.models.participant import ParticipantStudy, Task


class Study(Base):
    __tablename__ = "studies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    short_name: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    full_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    irb_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    description: Mapped[str] = mapped_column(Text, default="")
    header_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    header_url_label: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(30), default="ACTIVE", index=True)
    target_sample_size: Mapped[int] = mapped_column(Integer, default=0)
    recruitment_start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    recruitment_end_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    multi_study_participation_allowed: Mapped[bool] = mapped_column(Boolean, default=True)
    calendar_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    study_sites: Mapped[list["StudySite"]] = relationship("StudySite", back_populates="study", cascade="all, delete-orphan")
    study_users: Mapped[list["StudyUser"]] = relationship("StudyUser", back_populates="study", cascade="all, delete-orphan")
    statuses: Mapped[list["ParticipantStatus"]] = relationship("ParticipantStatus", back_populates="study", cascade="all, delete-orphan")
    custom_variables: Mapped[list["StudyCustomVariable"]] = relationship("StudyCustomVariable", back_populates="study", cascade="all, delete-orphan")
    recruitment_criteria: Mapped[list["StudyRecruitmentCriterion"]] = relationship("StudyRecruitmentCriterion", back_populates="study", cascade="all, delete-orphan")
    contact_relationships: Mapped[list["StudyContactRelationship"]] = relationship("StudyContactRelationship", back_populates="study", cascade="all, delete-orphan")
    surveys: Mapped[list["Survey"]] = relationship("Survey", back_populates="study")
    enrollments: Mapped[list["ParticipantStudy"]] = relationship("ParticipantStudy", back_populates="study")
    events: Mapped[list["StudyEvent"]] = relationship("StudyEvent", back_populates="study", cascade="all, delete-orphan")
    tasks: Mapped[list["Task"]] = relationship("Task", back_populates="study", foreign_keys="[Task.study_id]", cascade="all, delete-orphan")
    communication_templates: Mapped[list["CommunicationTemplate"]] = relationship("CommunicationTemplate", back_populates="study", cascade="all, delete-orphan")
    report_definitions: Mapped[list["ReportDefinition"]] = relationship("ReportDefinition", back_populates="study", cascade="all, delete-orphan")


class StudySite(Base):
    __tablename__ = "study_sites"
    __table_args__ = (
        UniqueConstraint("study_id", "site_id", name="uq_study_sites_study_site"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    site_id: Mapped[int] = mapped_column(ForeignKey("sites.id", ondelete="CASCADE"), index=True)
    status: Mapped[str] = mapped_column(String(30), default="ACTIVE")

    study: Mapped["Study"] = relationship("Study", back_populates="study_sites")
    site: Mapped["Site"] = relationship("Site", back_populates="study_sites")


class StudyUser(Base):
    __tablename__ = "study_users"
    __table_args__ = (
        UniqueConstraint("study_id", "user_id", name="uq_study_users_study_user"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    role: Mapped[str] = mapped_column(String(50), default="STUDY_STAFF")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    study: Mapped["Study"] = relationship("Study", back_populates="study_users")
    user: Mapped["User"] = relationship("User", back_populates="study_assignments")


class ParticipantStatus(Base):
    __tablename__ = "participant_statuses"
    __table_args__ = (
        UniqueConstraint("study_id", "name", name="uq_participant_statuses_study_name"),
        UniqueConstraint("id", "study_id", name="uq_participant_statuses_id_study"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(100))
    category: Mapped[str] = mapped_column(String(30), default="POTENTIAL")
    is_active_in_study: Mapped[bool] = mapped_column(Boolean, default=False)
    is_default: Mapped[bool] = mapped_column(Boolean, default=False)
    display_order: Mapped[int] = mapped_column(Integer, default=0)

    study: Mapped["Study"] = relationship("Study", back_populates="statuses")


class StudyCustomVariable(Base):
    __tablename__ = "study_custom_variables"
    __table_args__ = (
        UniqueConstraint("study_id", "name", name="uq_study_custom_variables_study_name"),
        UniqueConstraint("id", "study_id", name="uq_study_custom_variables_id_study"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(100))
    data_type: Mapped[str] = mapped_column(String(50), default="SINGLE_SELECT")
    is_global: Mapped[bool] = mapped_column(Boolean, default=False)
    is_consent: Mapped[bool] = mapped_column(Boolean, default=False)
    is_blind: Mapped[bool] = mapped_column(Boolean, default=False)
    options_json: Mapped[str] = mapped_column(Text, default="[]")
    description: Mapped[str] = mapped_column(Text, default="")

    study: Mapped["Study"] = relationship("Study", back_populates="custom_variables")


class StudyRecruitmentCriterion(Base):
    __tablename__ = "study_recruitment_criteria"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    criterion_type: Mapped[str] = mapped_column(String(50), index=True)
    name: Mapped[str] = mapped_column(String(100))
    sample_size: Mapped[int] = mapped_column(Integer, default=0)
    min_age: Mapped[int | None] = mapped_column(Integer, nullable=True)
    max_age: Mapped[int | None] = mapped_column(Integer, nullable=True)

    study: Mapped["Study"] = relationship("Study", back_populates="recruitment_criteria")


class StudyContactRelationship(Base):
    __tablename__ = "study_contact_relationships"
    __table_args__ = (
        UniqueConstraint("study_id", "name", name="uq_study_contact_relationships_study_name"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(100))
    is_default: Mapped[bool] = mapped_column(Boolean, default=False)

    study: Mapped["Study"] = relationship("Study", back_populates="contact_relationships")


class StudyEvent(Base):
    __tablename__ = "study_events"
    __table_args__ = (
        UniqueConstraint("id", "study_id", name="uq_study_events_id_study"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(100))
    duration_minutes: Mapped[int] = mapped_column(Integer, default=30)
    relative_to_event_id: Mapped[int | None] = mapped_column(ForeignKey("study_events.id", ondelete="SET NULL"), nullable=True)
    display_order: Mapped[int] = mapped_column(Integer, default=0)

    study: Mapped["Study"] = relationship("Study", back_populates="events")


class BulkTaskGroup(Base):
    __tablename__ = "bulk_task_groups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(100))
    trigger_event_id: Mapped[int | None] = mapped_column(ForeignKey("study_events.id", ondelete="SET NULL"), nullable=True)

    study: Mapped["Study"] = relationship("Study")
    trigger_event: Mapped["StudyEvent | None"] = relationship("StudyEvent")


class CommunicationTemplate(Base):
    __tablename__ = "communication_templates"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(100))
    channel: Mapped[str] = mapped_column(String(20), default="EMAIL")
    subject: Mapped[str | None] = mapped_column(String(255), nullable=True)
    body_template: Mapped[str] = mapped_column(Text, default="")
    trigger_event_id: Mapped[int | None] = mapped_column(ForeignKey("study_events.id", ondelete="SET NULL"), nullable=True)
    days_after_event: Mapped[int] = mapped_column(Integer, default=0)

    study: Mapped["Study"] = relationship("Study", back_populates="communication_templates")
    trigger_event: Mapped["StudyEvent | None"] = relationship("StudyEvent")


class ReportDefinition(Base):
    __tablename__ = "report_definitions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int | None] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), nullable=True, index=True)
    created_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    name: Mapped[str] = mapped_column(String(255))
    measure: Mapped[str] = mapped_column(String(100), default="PARTICIPANT_COUNT")
    dimensions_json: Mapped[str] = mapped_column(Text, default="[]")
    filters_json: Mapped[str] = mapped_column(Text, default="[]")
    sort_json: Mapped[str] = mapped_column(Text, default="{}")
    is_pivot: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    study: Mapped["Study | None"] = relationship("Study", back_populates="report_definitions")
    created_by: Mapped["User | None"] = relationship("User")
