from datetime import datetime
from pydantic import BaseModel


class AssignmentRequest(BaseModel):
    user_id: int
    survey_id: int


class AssignmentOut(BaseModel):
    id: int
    user_id: int
    user_email: str
    survey_id: int
    survey_title: str
    survey_status: str
    assigned_at: datetime | None = None


class AssignedSurveyOut(BaseModel):
    id: int
    title: str
    description: str
    public_token: str
    assigned_at: datetime | None = None
    completed: bool
