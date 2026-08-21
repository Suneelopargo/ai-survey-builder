from datetime import datetime
import secrets
from typing import TYPE_CHECKING
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.response import Response
    from app.models.assignment import SurveyAssignment


class Survey(Base):
    __tablename__ = "surveys"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(30), default="DRAFT")
    anonymous_responses: Mapped[bool] = mapped_column(Boolean, default=True)
    allow_multiple_responses: Mapped[bool] = mapped_column(Boolean, default=False)
    show_progress_bar: Mapped[bool] = mapped_column(Boolean, default=True)
    thank_you_message: Mapped[str] = mapped_column(Text, default="Thank you for your valuable feedback!")
    public_token: Mapped[str] = mapped_column(
        String(64), unique=True, index=True, default=lambda: secrets.token_urlsafe(32)
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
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


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"))
    position: Mapped[int] = mapped_column(Integer, default=0)
    type: Mapped[str] = mapped_column(String(50))
    text: Mapped[str] = mapped_column(Text)
    required: Mapped[bool] = mapped_column(Boolean, default=False)
    options_json: Mapped[str] = mapped_column(Text, default="[]")

    survey: Mapped["Survey"] = relationship("Survey", back_populates="questions")


class LogicRule(Base):
    __tablename__ = "logic_rules"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"))
    if_question_id: Mapped[int] = mapped_column(Integer)
    condition: Mapped[str] = mapped_column(String(30))
    value: Mapped[str] = mapped_column(String(255))
    then_question_id: Mapped[int] = mapped_column(Integer)

    survey: Mapped["Survey"] = relationship("Survey", back_populates="logic_rules")


class SurveySection(Base):
    __tablename__ = "survey_sections"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    position: Mapped[int] = mapped_column(Integer, default=0)

    survey: Mapped["Survey"] = relationship("Survey", back_populates="sections")
