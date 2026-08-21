from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class QuestionIn(BaseModel):
    type: str
    text: str
    required: bool = False
    options: list[str] = Field(default_factory=list)

    @field_validator("type")
    @classmethod
    def validate_type(cls, value: str) -> str:
        allowed = {
            "Single Choice", "Multiple Choice", "Rating", "Yes / No", "Dropdown",
            "Short Text", "Paragraph", "Number", "Date", "Date Time", "Email",
            "Phone", "File Upload", "Net Promoter Score", "Matrix / Likert", "Section / Page",
        }
        if value not in allowed:
            raise ValueError(f"Unsupported question type: {value}")
        return value


class QuestionOut(QuestionIn):
    id: int
    position: int


class LogicRuleIn(BaseModel):
    if_question_id: int
    condition: str = "is"
    value: str
    then_question_id: int


class LogicRuleOut(LogicRuleIn):
    id: int


class SectionIn(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = ""


class SectionOut(SectionIn):
    id: int
    position: int


class SurveyCreate(BaseModel):
    title: str
    description: str = ""
    questions: list[QuestionIn] = Field(default_factory=list)
    sections: list[SectionIn] = Field(default_factory=list)


class SurveyUpdate(BaseModel):
    title: str
    description: str = ""
    status: str = "DRAFT"
    anonymous_responses: bool = True
    allow_multiple_responses: bool = False
    show_progress_bar: bool = True
    thank_you_message: str = "Thank you for your valuable feedback!"
    questions: list[QuestionIn] = Field(default_factory=list)
    logic_rules: list[LogicRuleIn] = Field(default_factory=list)
    sections: list[SectionIn] = Field(default_factory=list)


class SurveyOut(BaseModel):
    id: int
    title: str
    description: str
    status: str
    anonymous_responses: bool
    allow_multiple_responses: bool
    show_progress_bar: bool
    thank_you_message: str
    public_token: str
    created_at: datetime | None = None
    updated_at: datetime | None = None
    questions: list[QuestionOut]
    logic_rules: list[LogicRuleOut]
    sections: list[SectionOut] = Field(default_factory=list)
