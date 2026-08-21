from typing import Any
from pydantic import BaseModel
from app.modules.surveys.schemas import SurveyOut


class DashboardOut(BaseModel):
    total_surveys: int
    draft_surveys: int
    published_surveys: int
    total_responses: int
    completion_rate: float
    recent_surveys: list[SurveyOut]
    responses_by_day: list[dict[str, Any]]


class AnalyticsOut(BaseModel):
    total_responses: int
    completed_responses: int
    completion_rate: float
    average_rating: float | None = None
    responses_by_day: list[dict[str, Any]]
