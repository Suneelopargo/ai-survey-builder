from datetime import datetime
from typing import Any
from pydantic import BaseModel


class ResponseAnswerIn(BaseModel):
    question_id: int
    value: Any


class PublicResponseIn(BaseModel):
    answers: list[ResponseAnswerIn]
    session_token: str | None = None


class ResponseAnswerOut(ResponseAnswerIn):
    id: int
    question_text: str | None = None


class ResponseOut(BaseModel):
    id: int
    survey_id: int
    survey_title: str | None = None
    user_email: str | None = None
    status: str
    started_at: datetime | None = None
    completed_at: datetime | None = None
    answers: list[ResponseAnswerOut]
