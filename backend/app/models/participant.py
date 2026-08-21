from datetime import date, datetime
from typing import TYPE_CHECKING
from sqlalchemy import BigInteger, Date, DateTime, ForeignKey, ForeignKeyConstraint, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.study import Study, StudyEvent, StudyCustomVariable, ParticipantStatus
    from app.models.organization import Site
    from app.models.user import User
    from app.models.survey import Survey
    from app.models.response import Response


class Participant(Base):
    __tablename__ = "participants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(100), index=True)
    last_name: Mapped[str] = mapped_column(String(100), index=True)
    email: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True, index=True)
    phone: Mapped[str | None] = mapped_column(String(50), nullable=True, index=True)
    date_of_birth: Mapped[date | None] = mapped_column(Date, nullable=True)
    sex_gender: Mapped[str | None] = mapped_column(String(50), nullable=True)
    ethnicity: Mapped[str | None] = mapped_column(String(50), nullable=True)
    race: Mapped[str | None] = mapped_column(String(50), nullable=True)
    contact_preference: Mapped[str | None] = mapped_column(String(50), default="EMAIL")
    availability_status: Mapped[str] = mapped_column(String(50), default="AVAILABLE")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    enrollments: Mapped[list["ParticipantStudy"]] = relationship("ParticipantStudy", back_populates="participant")


class ParticipantStudy(Base):
    __tablename__ = "participant_studies"
    __table_args__ = (
        UniqueConstraint("study_id", "participant_id", name="uq_participant_studies_study_participant"),
        UniqueConstraint("id", "study_id", name="uq_participant_studies_id_study"),
        ForeignKeyConstraint(
            ["status_id", "study_id"],
            ["participant_statuses.id", "participant_statuses.study_id"],
            name="fk_participant_studies_status_study",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["study_id", "site_id"],
            ["study_sites.study_id", "study_sites.site_id"],
            name="fk_participant_studies_site_study",
            ondelete="RESTRICT",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    participant_id: Mapped[int] = mapped_column(ForeignKey("participants.id", ondelete="RESTRICT"), index=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="RESTRICT"), index=True)
    site_id: Mapped[int | None] = mapped_column(ForeignKey("sites.id", ondelete="SET NULL"), nullable=True, index=True)
    study_participant_id: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    stage: Mapped[str] = mapped_column(String(30), default="POTENTIAL")
    status_id: Mapped[int] = mapped_column(ForeignKey("participant_statuses.id", ondelete="RESTRICT"), index=True)
    recruitment_source: Mapped[str | None] = mapped_column(String(100), nullable=True)
    enrolled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    withdrawn_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    participant: Mapped["Participant"] = relationship("Participant", back_populates="enrollments")
    study: Mapped["Study"] = relationship("Study", back_populates="enrollments", foreign_keys=[study_id])
    status: Mapped["ParticipantStatus"] = relationship("ParticipantStatus", foreign_keys=[status_id])
    site: Mapped["Site | None"] = relationship("Site", foreign_keys=[site_id])
    variable_values: Mapped[list["ParticipantVariableValue"]] = relationship(
        "ParticipantVariableValue", back_populates="enrollment", cascade="all, delete-orphan"
    )
    events: Mapped[list["ParticipantEvent"]] = relationship(
        "ParticipantEvent", back_populates="enrollment", cascade="all, delete-orphan"
    )
    tasks: Mapped[list["Task"]] = relationship(
        "Task",
        back_populates="enrollment",
        foreign_keys="[Task.participant_study_id, Task.study_id]",
        primaryjoin="and_(Task.participant_study_id==ParticipantStudy.id, Task.study_id==ParticipantStudy.study_id)",
        overlaps="study,tasks",
        cascade="all, delete-orphan",
    )
    consents: Mapped[list["ParticipantConsent"]] = relationship(
        "ParticipantConsent", back_populates="enrollment", cascade="all, delete-orphan"
    )
    contacts: Mapped[list["ParticipantContact"]] = relationship(
        "ParticipantContact", back_populates="enrollment", cascade="all, delete-orphan"
    )


class ParticipantVariableValue(Base):
    __tablename__ = "participant_variable_values"
    __table_args__ = (
        UniqueConstraint("participant_study_id", "custom_variable_id", name="uq_part_var_study_variable"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    participant_study_id: Mapped[int] = mapped_column(ForeignKey("participant_studies.id", ondelete="CASCADE"), index=True)
    custom_variable_id: Mapped[int] = mapped_column(ForeignKey("study_custom_variables.id", ondelete="CASCADE"), index=True)
    response_id: Mapped[int | None] = mapped_column(ForeignKey("responses.id", ondelete="SET NULL"), nullable=True, index=True)
    value: Mapped[str] = mapped_column(Text, default="")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    enrollment: Mapped["ParticipantStudy"] = relationship("ParticipantStudy", back_populates="variable_values")
    variable: Mapped["StudyCustomVariable"] = relationship("StudyCustomVariable")


class ParticipantContact(Base):
    __tablename__ = "participant_contacts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    participant_study_id: Mapped[int] = mapped_column(ForeignKey("participant_studies.id", ondelete="CASCADE"), index=True)
    contacted_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    contact_type: Mapped[str] = mapped_column(String(50), default="Phone Call")
    contact_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    method: Mapped[str | None] = mapped_column(String(50), nullable=True)
    spoke_to: Mapped[str | None] = mapped_column(String(100), nullable=True)
    regarding: Mapped[str | None] = mapped_column(String(255), nullable=True)
    outcome: Mapped[str | None] = mapped_column(String(100), nullable=True)
    comments: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(50), default="COMPLETED")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    enrollment: Mapped["ParticipantStudy"] = relationship("ParticipantStudy", back_populates="contacts")
    contacted_by: Mapped["User | None"] = relationship("User")


class ParticipantEvent(Base):
    __tablename__ = "participant_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    participant_study_id: Mapped[int] = mapped_column(ForeignKey("participant_studies.id", ondelete="CASCADE"), index=True)
    study_event_id: Mapped[int] = mapped_column(ForeignKey("study_events.id", ondelete="CASCADE"), index=True)
    scheduled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    status: Mapped[str] = mapped_column(String(30), default="SCHEDULED")
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    enrollment: Mapped["ParticipantStudy"] = relationship("ParticipantStudy", back_populates="events")
    event: Mapped["StudyEvent"] = relationship("StudyEvent")


class Task(Base):
    __tablename__ = "tasks"
    __table_args__ = (
        ForeignKeyConstraint(
            ["participant_study_id", "study_id"],
            ["participant_studies.id", "participant_studies.study_id"],
            name="fk_tasks_participant_study_scope",
            ondelete="CASCADE",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    participant_study_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    assigned_to_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(30), default="PENDING", index=True)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    study: Mapped["Study"] = relationship("Study", back_populates="tasks", foreign_keys=[study_id])
    enrollment: Mapped["ParticipantStudy | None"] = relationship(
        "ParticipantStudy",
        back_populates="tasks",
        foreign_keys=[participant_study_id, study_id],
        primaryjoin="and_(Task.participant_study_id==ParticipantStudy.id, Task.study_id==ParticipantStudy.study_id)",
        overlaps="study,tasks",
    )
    assignee: Mapped["User | None"] = relationship("User")


class CommunicationLog(Base):
    __tablename__ = "communication_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int] = mapped_column(ForeignKey("studies.id", ondelete="CASCADE"), index=True)
    participant_id: Mapped[int] = mapped_column(ForeignKey("participants.id", ondelete="RESTRICT"), index=True)
    template_id: Mapped[int | None] = mapped_column(ForeignKey("communication_templates.id", ondelete="SET NULL"), nullable=True, index=True)
    recipient_address: Mapped[str] = mapped_column(String(255))
    channel: Mapped[str] = mapped_column(String(20), default="EMAIL")
    status: Mapped[str] = mapped_column(String(30), default="SENT")
    sent_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), index=True)

    participant: Mapped["Participant"] = relationship("Participant")


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    file_name: Mapped[str] = mapped_column(String(255))
    storage_key: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    content_type: Mapped[str] = mapped_column(String(100))
    file_size_bytes: Mapped[int] = mapped_column(BigInteger)
    checksum_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ParticipantConsent(Base):
    __tablename__ = "participant_consents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    participant_study_id: Mapped[int] = mapped_column(ForeignKey("participant_studies.id", ondelete="RESTRICT"), index=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="RESTRICT"), index=True)
    signature_data: Mapped[str] = mapped_column(Text)
    signed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    counter_signed_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    counter_signed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    pdf_document_id: Mapped[int | None] = mapped_column(ForeignKey("documents.id", ondelete="SET NULL"), nullable=True)

    enrollment: Mapped["ParticipantStudy"] = relationship("ParticipantStudy", back_populates="consents")
    survey: Mapped["Survey"] = relationship("Survey")
    countersigner: Mapped["User | None"] = relationship("User")
    pdf_document: Mapped["Document | None"] = relationship("Document")
