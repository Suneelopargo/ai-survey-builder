from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.survey import Survey, SurveyVersion, Question
    from app.models.study import Study
    from app.models.participant import Participant, ParticipantStudy


class Response(Base):
    __tablename__ = "responses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    survey_version_id: Mapped[int | None] = mapped_column(ForeignKey("survey_versions.id", ondelete="SET NULL"), nullable=True, index=True)
    study_id: Mapped[int | None] = mapped_column(ForeignKey("studies.id", ondelete="SET NULL"), nullable=True, index=True)
    participant_id: Mapped[int | None] = mapped_column(ForeignKey("participants.id", ondelete="SET NULL"), nullable=True, index=True)
    participant_study_id: Mapped[int | None] = mapped_column(ForeignKey("participant_studies.id", ondelete="SET NULL"), nullable=True, index=True)
    user_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    submission_type: Mapped[str] = mapped_column(String(30), default="EXTERNAL")
    status: Mapped[str] = mapped_column(String(30), default="COMPLETED", index=True)
    session_token: Mapped[str | None] = mapped_column(String(128), nullable=True, index=True)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    survey: Mapped["Survey"] = relationship("Survey", back_populates="responses")
    version: Mapped["SurveyVersion | None"] = relationship("SurveyVersion")
    study: Mapped["Study | None"] = relationship("Study")
    participant: Mapped["Participant | None"] = relationship("Participant")
    enrollment: Mapped["ParticipantStudy | None"] = relationship("ParticipantStudy")
    user: Mapped["User | None"] = relationship("User")
    answers: Mapped[list["ResponseAnswer"]] = relationship(
        "ResponseAnswer", back_populates="response", cascade="all, delete-orphan"
    )


class ResponseAnswer(Base):
    __tablename__ = "response_answers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    response_id: Mapped[int] = mapped_column(ForeignKey("responses.id", ondelete="CASCADE"), index=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), index=True)
    value: Mapped[str] = mapped_column(Text, default="")

    response: Mapped["Response"] = relationship("Response", back_populates="answers")
    question: Mapped["Question"] = relationship("Question")
