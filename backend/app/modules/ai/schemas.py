from pydantic import BaseModel, Field
from app.modules.surveys.schemas import QuestionIn


class GenerateRequest(BaseModel):
    prompt: str
    question_count: int = 10
    audience: str = "Customers / Patients"
    language: str = "English"


class GenerateResponse(BaseModel):
    title: str
    description: str
    questions: list[QuestionIn]


class LogicSuggestionIn(BaseModel):
    if_question_index: int
    condition: str = "is"
    value: str
    then_question_index: int


class LogicSuggestionRequest(BaseModel):
    questions: list[QuestionIn]


class LogicSuggestionResponse(BaseModel):
    rules: list[LogicSuggestionIn]


class ResponseAssessmentOut(BaseModel):
    score: int = Field(ge=0, le=100)
    severity: str
    current_status: str
    summary: str
    contributing_factors: list[str]
    recommended_follow_up: list[str]
    disclaimer: str


class ResponseAssessmentRequest(BaseModel):
    response_id: int
