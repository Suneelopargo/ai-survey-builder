from datetime import datetime
import secrets
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.response import Response
    from app.models.assignment import SurveyAssignment
    from app.models.study import Study, StudyCustomVariable, ParticipantStatus
    from app.models.user import User


class Survey(Base):
    __tablename__ = "surveys"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    study_id: Mapped[int | None] = mapped_column(ForeignKey("studies.id", ondelete="SET NULL"), nullable=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(30), default="DRAFT", index=True)
    anonymous_responses: Mapped[bool] = mapped_column(Boolean, default=True)
    allow_multiple_responses: Mapped[bool] = mapped_column(Boolean, default=False)
    show_progress_bar: Mapped[bool] = mapped_column(Boolean, default=True)
    thank_you_message: Mapped[str] = mapped_column(Text, default="Thank you for your valuable feedback!")
    is_global_submission: Mapped[bool] = mapped_column(Boolean, default=False)
    trigger_email_notification: Mapped[bool] = mapped_column(Boolean, default=False)
    enable_econsent_countersign: Mapped[bool] = mapped_column(Boolean, default=False)
    require_recaptcha: Mapped[bool] = mapped_column(Boolean, default=False)
    public_token: Mapped[str] = mapped_column(
        String(64), unique=True, index=True, default=lambda: secrets.token_urlsafe(32)
    )
    definition_json: Mapped[str] = mapped_column(Text, default="{}")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    study: Mapped["Study | None"] = relationship("Study", back_populates="surveys")
    versions: Mapped[list["SurveyVersion"]] = relationship(
        "SurveyVersion", back_populates="survey", cascade="all, delete-orphan", order_by="SurveyVersion.version_number"
    )
    questions: Mapped[list["Question"]] = relationship(
        "Question", back_populates="survey", cascade="all, delete-orphan", order_by="Question.position"
    )
    logic_rules: Mapped[list["LogicRule"]] = relationship(
        "LogicRule", back_populates="survey", cascade="all, delete-orphan"
    )
    sections: Mapped[list["SurveySection"]] = relationship(
        "SurveySection", back_populates="survey", cascade="all, delete-orphan", order_by="SurveySection.position"
    )
    responses: Mapped[list["Response"]] = relationship(
        "Response", back_populates="survey", cascade="all, delete-orphan"
    )
    assignments: Mapped[list["SurveyAssignment"]] = relationship(
        "SurveyAssignment", back_populates="survey", cascade="all, delete-orphan"
    )


class SurveyVersion(Base):
    __tablename__ = "survey_versions"
    __table_args__ = (UniqueConstraint("survey_id", "version_number", name="uq_survey_versions_survey_version"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    version_number: Mapped[int] = mapped_column(Integer, default=1)
    definition_json: Mapped[str] = mapped_column(Text, default="{}")
    status: Mapped[str] = mapped_column(String(30), default="PUBLISHED")
    published_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    published_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    survey: Mapped["Survey"] = relationship("Survey", back_populates="versions")
    publisher: Mapped["User | None"] = relationship("User")


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    custom_variable_id: Mapped[int | None] = mapped_column(ForeignKey("study_custom_variables.id", ondelete="SET NULL"), nullable=True, index=True)
    position: Mapped[int] = mapped_column(Integer, default=0)
    type: Mapped[str] = mapped_column(String(50))
    text: Mapped[str] = mapped_column(Text)
    required: Mapped[bool] = mapped_column(Boolean, default=False)
    options_json: Mapped[str] = mapped_column(Text, default="[]")

    survey: Mapped["Survey"] = relationship("Survey", back_populates="questions")
    custom_variable: Mapped["StudyCustomVariable | None"] = relationship("StudyCustomVariable")
    options: Mapped[list["QuestionOption"]] = relationship(
        "QuestionOption", back_populates="question", cascade="all, delete-orphan", order_by="QuestionOption.position"
    )


class QuestionOption(Base):
    __tablename__ = "question_options"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), index=True)
    label: Mapped[str] = mapped_column(String(255))
    value: Mapped[str] = mapped_column(String(255))
    position: Mapped[int] = mapped_column(Integer, default=0)

    question: Mapped["Question"] = relationship("Question", back_populates="options")


class LogicRule(Base):
    __tablename__ = "logic_rules"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    if_question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), index=True)
    condition: Mapped[str] = mapped_column(String(30))
    value: Mapped[str] = mapped_column(String(255))
    then_action: Mapped[str] = mapped_column(String(30), default="SHOW_QUESTION")
    then_question_id: Mapped[int | None] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), nullable=True)
    then_status_id: Mapped[int | None] = mapped_column(ForeignKey("participant_statuses.id", ondelete="SET NULL"), nullable=True)

    survey: Mapped["Survey"] = relationship("Survey", back_populates="logic_rules")
    if_question: Mapped["Question"] = relationship("Question", foreign_keys=[if_question_id])
    then_question: Mapped["Question | None"] = relationship("Question", foreign_keys=[then_question_id])
    then_status: Mapped["ParticipantStatus | None"] = relationship("ParticipantStatus")


class SurveySection(Base):
    __tablename__ = "survey_sections"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    position: Mapped[int] = mapped_column(Integer, default=0)

    survey: Mapped["Survey"] = relationship("Survey", back_populates="sections")
