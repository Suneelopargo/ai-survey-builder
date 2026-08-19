from contextlib import asynccontextmanager
import json
import os
import secrets
import csv
import io
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, field_validator
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint, create_engine, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, sessionmaker
import jwt
from pwdlib import PasswordHash

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:New_password@127.0.0.1:5432/surveydb"
)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
JWT_SECRET = os.getenv("JWT_SECRET", "development-only-change-me")
JWT_ALGORITHM = "HS256"
password_hash = PasswordHash.recommended()
bearer = HTTPBearer(auto_error=False)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(30), default="USER", index=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    assignments: Mapped[list["SurveyAssignment"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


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
    public_token: Mapped[str] = mapped_column(String(64), unique=True, index=True, default=lambda: secrets.token_urlsafe(32))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    questions: Mapped[list["Question"]] = relationship(
        back_populates="survey", cascade="all, delete-orphan", order_by="Question.position"
    )
    logic_rules: Mapped[list["LogicRule"]] = relationship(
        back_populates="survey", cascade="all, delete-orphan"
    )
    sections: Mapped[list["SurveySection"]] = relationship(
        back_populates="survey", cascade="all, delete-orphan", order_by="SurveySection.position"
    )
    responses: Mapped[list["Response"]] = relationship(back_populates="survey", cascade="all, delete-orphan")
    assignments: Mapped[list["SurveyAssignment"]] = relationship(
        back_populates="survey", cascade="all, delete-orphan"
    )


class SurveyAssignment(Base):
    __tablename__ = "survey_assignments"
    __table_args__ = (UniqueConstraint("user_id", "survey_id", name="uq_survey_assignments_user_survey"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    assigned_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped["User"] = relationship(back_populates="assignments")
    survey: Mapped["Survey"] = relationship(back_populates="assignments")


class Question(Base):
    __tablename__ = "questions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"))
    position: Mapped[int] = mapped_column(Integer, default=0)
    type: Mapped[str] = mapped_column(String(50))
    text: Mapped[str] = mapped_column(Text)
    required: Mapped[bool] = mapped_column(Boolean, default=False)
    options_json: Mapped[str] = mapped_column(Text, default="[]")

    survey: Mapped["Survey"] = relationship(back_populates="questions")


class LogicRule(Base):
    __tablename__ = "logic_rules"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"))
    if_question_id: Mapped[int] = mapped_column(Integer)
    condition: Mapped[str] = mapped_column(String(30))
    value: Mapped[str] = mapped_column(String(255))
    then_question_id: Mapped[int] = mapped_column(Integer)

    survey: Mapped["Survey"] = relationship(back_populates="logic_rules")


class SurveySection(Base):
    __tablename__ = "survey_sections"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, default="")
    position: Mapped[int] = mapped_column(Integer, default=0)
    survey: Mapped["Survey"] = relationship(back_populates="sections")


class Response(Base):
    __tablename__ = "responses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    status: Mapped[str] = mapped_column(String(30), default="COMPLETED", index=True)
    session_token: Mapped[str | None] = mapped_column(String(128), nullable=True, index=True)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    survey: Mapped["Survey"] = relationship(back_populates="responses")
    user: Mapped["User | None"] = relationship()
    answers: Mapped[list["ResponseAnswer"]] = relationship(back_populates="response", cascade="all, delete-orphan")


class ResponseAnswer(Base):
    __tablename__ = "response_answers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    response_id: Mapped[int] = mapped_column(ForeignKey("responses.id", ondelete="CASCADE"), index=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), index=True)
    value: Mapped[str] = mapped_column(Text, default="")
    response: Mapped["Response"] = relationship(back_populates="answers")
    question: Mapped["Question"] = relationship()


class AuditLog(Base):
    __tablename__ = "audit_logs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("surveys.id", ondelete="CASCADE"), index=True)
    action: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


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


class RegisterRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(RegisterRequest):
    pass


class UserOut(BaseModel):
    id: int
    email: str
    role: str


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


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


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


@asynccontextmanager
async def lifespan(app: FastAPI):
    admin_email = os.getenv("ADMIN_EMAIL")
    admin_password = os.getenv("ADMIN_PASSWORD")
    if admin_email and admin_password:
        session = SessionLocal()
        try:
            if not session.scalar(select(User).where(User.email == admin_email.lower())):
                session.add(User(email=admin_email.lower(), password_hash=password_hash.hash(admin_password), role="ADMIN"))
                session.commit()
        finally:
            session.close()
    yield


app = FastAPI(title="Survey Builder API", version="1.0.0", lifespan=lifespan)

cors_origins = [origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def db():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def create_access_token(user: User) -> str:
    return jwt.encode(
        {"sub": str(user.id), "email": user.email, "role": user.role},
        JWT_SECRET,
        algorithm=JWT_ALGORITHM,
    )


def current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    session: Session = Depends(db),
) -> User:
    if not credentials:
        raise HTTPException(401, "Authentication required")
    try:
        payload = jwt.decode(credentials.credentials, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError) as exc:
        raise HTTPException(401, "Invalid authentication token") from exc
    user = session.get(User, user_id)
    if not user or not user.is_active:
        raise HTTPException(401, "User is inactive or does not exist")
    return user


def admin_user(user: User = Depends(current_user)) -> User:
    if user.role != "ADMIN":
        raise HTTPException(403, "Administrator role required")
    return user


def survey_to_dict(s: Survey) -> dict[str, Any]:
    return {
        "id": s.id,
        "title": s.title,
        "description": s.description,
        "status": s.status,
        "anonymous_responses": s.anonymous_responses,
        "allow_multiple_responses": s.allow_multiple_responses,
        "show_progress_bar": s.show_progress_bar,
        "thank_you_message": s.thank_you_message,
        "public_token": s.public_token,
        "created_at": s.created_at,
        "updated_at": s.updated_at,
        "questions": [
            {
                "id": q.id,
                "position": q.position,
                "type": q.type,
                "text": q.text,
                "required": q.required,
                "options": json.loads(q.options_json or "[]"),
            }
            for q in s.questions
        ],
        "logic_rules": [
            {
                "id": r.id,
                "if_question_id": r.if_question_id,
                "condition": r.condition,
                "value": r.value,
                "then_question_id": r.then_question_id,
            }
            for r in s.logic_rules
        ],
        "sections": [
            {"id": section.id, "position": section.position, "title": section.title, "description": section.description}
            for section in s.sections
        ],
    }


def response_to_dict(response: Response) -> dict[str, Any]:
    return {
        "id": response.id,
        "survey_id": response.survey_id,
        "survey_title": response.survey.title if response.survey else None,
        "user_email": response.user.email if response.user else None,
        "status": response.status,
        "started_at": response.started_at,
        "completed_at": response.completed_at,
        "answers": [
            {"id": answer.id, "question_id": answer.question_id, "question_text": answer.question.text if answer.question else None, "value": json.loads(answer.value)}
            for answer in response.answers
        ],
    }


def mock_assess_response(response: Response) -> ResponseAssessmentOut:
    answer_text = " ".join(str(json.loads(answer.value)) for answer in response.answers).lower()
    concern_words = ("poor", "bad", "difficult", "no", "never", "severe", "high", "pain", "smoking")
    concern_count = sum(answer_text.count(word) for word in concern_words)
    score = max(15, min(95, 35 + concern_count * 8))
    severity = "Low" if score < 40 else "Moderate" if score < 70 else "High"
    return ResponseAssessmentOut(
        score=score,
        severity=severity,
        current_status="Needs review" if severity != "Low" else "Generally stable",
        summary="The response was reviewed against the survey answers and flagged areas that may need follow-up.",
        contributing_factors=["Answer patterns indicate areas requiring attention." if concern_count else "No strong concern pattern detected in the submitted answers."],
        recommended_follow_up=["Review the individual answers with the appropriate care team.", "Contact the respondent for clarification where needed."],
        disclaimer="AI-assisted screening only. This is not a medical diagnosis or clinical decision.",
    )


def openai_assess_response(response: Response) -> ResponseAssessmentOut:
    client = OpenAI(api_key=OPENAI_API_KEY)
    schema = {
        "type": "object",
        "properties": {
            "score": {"type": "integer", "minimum": 0, "maximum": 100},
            "severity": {"type": "string", "enum": ["Low", "Moderate", "High"]},
            "current_status": {"type": "string"},
            "summary": {"type": "string"},
            "contributing_factors": {"type": "array", "items": {"type": "string"}},
            "recommended_follow_up": {"type": "array", "items": {"type": "string"}},
            "disclaimer": {"type": "string"},
        },
        "required": ["score", "severity", "current_status", "summary", "contributing_factors", "recommended_follow_up", "disclaimer"],
        "additionalProperties": False,
    }
    survey_context = "\n".join(f"Q: {answer.question.text}\nA: {json.loads(answer.value)}" for answer in response.answers if answer.question)
    instruction = f"""
Review this survey response for operational follow-up only. Compare the answers with the question context.
Do not diagnose, infer a disease, or recommend treatment. Return a transparent 0-100 concern score,
Low/Moderate/High severity band, current status, concise summary, evidence-based contributing factors,
and non-clinical follow-up suggestions. Mention uncertainty where answers are incomplete.

Survey response:
{survey_context}
"""
    result = client.responses.create(
        model=OPENAI_MODEL,
        input=instruction,
        text={"format": {"type": "json_schema", "name": "response_assessment", "strict": True, "schema": schema}},
    )
    return ResponseAssessmentOut.model_validate(json.loads(result.output_text))


@app.get("/api/health")
def health():
    return {"status": "UP"}


@app.post("/api/auth/register", response_model=TokenOut)
def register(payload: RegisterRequest, session: Session = Depends(db)):
    email = payload.email.strip().lower()
    if session.scalar(select(User).where(User.email == email)):
        raise HTTPException(409, "Email is already registered")
    user = User(email=email, password_hash=password_hash.hash(payload.password), role="USER")
    session.add(user)
    session.commit()
    session.refresh(user)
    return {"access_token": create_access_token(user), "user": user}


@app.post("/api/auth/login", response_model=TokenOut)
def login(payload: LoginRequest, session: Session = Depends(db)):
    user = session.scalar(select(User).where(User.email == payload.email.strip().lower()))
    if not user or not user.is_active or not password_hash.verify(payload.password, user.password_hash):
        raise HTTPException(401, "Invalid email or password")
    return {"access_token": create_access_token(user), "user": user}


@app.get("/api/auth/me", response_model=UserOut)
def me(user: User = Depends(current_user)):
    return user


@app.post("/api/auth/users", response_model=UserOut)
def create_user(payload: RegisterRequest, session: Session = Depends(db), _: User = Depends(admin_user)):
    email = payload.email.strip().lower()
    if session.scalar(select(User).where(User.email == email)):
        raise HTTPException(409, "Email is already registered")
    user = User(email=email, password_hash=password_hash.hash(payload.password), role="USER")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@app.get("/api/auth/users", response_model=list[UserOut])
def list_users(session: Session = Depends(db), _: User = Depends(admin_user)):
    return session.scalars(select(User).where(User.role == "USER").order_by(User.email)).all()


def assignment_to_dict(assignment: SurveyAssignment) -> dict[str, Any]:
    return {
        "id": assignment.id,
        "user_id": assignment.user_id,
        "user_email": assignment.user.email,
        "survey_id": assignment.survey_id,
        "survey_title": assignment.survey.title,
        "survey_status": assignment.survey.status,
        "assigned_at": assignment.assigned_at,
    }


@app.get("/api/assignments", response_model=list[AssignmentOut])
def list_assignments(session: Session = Depends(db), _: User = Depends(admin_user)):
    assignments = session.scalars(
        select(SurveyAssignment).join(SurveyAssignment.user).join(SurveyAssignment.survey).order_by(SurveyAssignment.id.desc())
    ).all()
    return [assignment_to_dict(assignment) for assignment in assignments]


@app.post("/api/assignments", response_model=AssignmentOut)
def assign_survey(payload: AssignmentRequest, session: Session = Depends(db), _: User = Depends(admin_user)):
    user = session.get(User, payload.user_id)
    survey = session.get(Survey, payload.survey_id)
    if not user or user.role != "USER":
        raise HTTPException(404, "Respondent not found")
    if not survey:
        raise HTTPException(404, "Survey not found")
    if survey.status != "PUBLISHED":
        raise HTTPException(422, "Only published surveys can be assigned")
    assignment = session.scalar(select(SurveyAssignment).where(
        SurveyAssignment.user_id == user.id, SurveyAssignment.survey_id == survey.id
    ))
    if assignment:
        return assignment_to_dict(assignment)
    assignment = SurveyAssignment(user_id=user.id, survey_id=survey.id)
    session.add(assignment)
    session.commit()
    session.refresh(assignment)
    return assignment_to_dict(assignment)


@app.delete("/api/assignments/{assignment_id}")
def unassign_survey(assignment_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    assignment = session.get(SurveyAssignment, assignment_id)
    if not assignment:
        raise HTTPException(404, "Assignment not found")
    session.delete(assignment)
    session.commit()
    return {"deleted": True}


@app.get("/api/me/assigned-surveys", response_model=list[AssignedSurveyOut])
def my_assigned_surveys(session: Session = Depends(db), user: User = Depends(current_user)):
    assignments = session.scalars(
        select(SurveyAssignment).join(SurveyAssignment.survey).where(
            SurveyAssignment.user_id == user.id, Survey.status == "PUBLISHED"
        ).order_by(SurveyAssignment.id.desc())
    ).all()
    completed_ids = set(session.scalars(select(Response.survey_id).where(
        Response.user_id == user.id, Response.status == "COMPLETED"
    )).all())
    return [
        {
            "id": assignment.survey.id,
            "title": assignment.survey.title,
            "description": assignment.survey.description,
            "public_token": assignment.survey.public_token,
            "assigned_at": assignment.assigned_at,
            "completed": assignment.survey.id in completed_ids,
        }
        for assignment in assignments
    ]


@app.get("/api/surveys", response_model=list[SurveyOut])
def list_surveys(session: Session = Depends(db), _: User = Depends(admin_user)):
    surveys = session.scalars(select(Survey).order_by(Survey.id.desc())).all()
    return [survey_to_dict(s) for s in surveys]


@app.get("/api/surveys/{survey_id}", response_model=SurveyOut)
def get_survey(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")
    return survey_to_dict(survey)


@app.post("/api/surveys", response_model=SurveyOut)
def create_survey(payload: SurveyCreate, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = Survey(title=payload.title, description=payload.description)
    session.add(survey)
    session.flush()

    for position, q in enumerate(payload.questions):
        session.add(Question(
            survey_id=survey.id,
            position=position,
            type=q.type,
            text=q.text,
            required=q.required,
            options_json=json.dumps(q.options),
        ))
    for position, section in enumerate(payload.sections):
        session.add(SurveySection(
            survey_id=survey.id,
            position=position,
            title=section.title,
            description=section.description,
        ))
    session.add(AuditLog(survey_id=survey.id, action="created"))

    session.commit()
    session.refresh(survey)
    return survey_to_dict(survey)


@app.put("/api/surveys/{survey_id}", response_model=SurveyOut)
def update_survey(survey_id: int, payload: SurveyUpdate, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")

    old_question_positions = {question.id: question.position for question in survey.questions}
    survey.title = payload.title
    survey.description = payload.description
    survey.status = payload.status
    survey.anonymous_responses = payload.anonymous_responses
    survey.allow_multiple_responses = payload.allow_multiple_responses
    survey.show_progress_bar = payload.show_progress_bar
    survey.thank_you_message = payload.thank_you_message

    survey.questions.clear()
    session.flush()

    for position, q in enumerate(payload.questions):
        survey.questions.append(Question(
            position=position,
            type=q.type,
            text=q.text,
            required=q.required,
            options_json=json.dumps(q.options),
        ))

    survey.logic_rules.clear()
    session.flush()

    # The frontend sends question IDs. Since questions are replaced on update,
    # logic references are best handled after the first persistence cycle.
    # For the POC, rules are stored when their IDs are valid integer references.
    new_questions = list(survey.questions)
    for r in payload.logic_rules:
        if r.if_question_id != r.then_question_id and r.if_question_id in old_question_positions and r.then_question_id in old_question_positions:
            if_position = old_question_positions[r.if_question_id]
            then_position = old_question_positions[r.then_question_id]
            if if_position < len(new_questions) and then_position < len(new_questions):
                survey.logic_rules.append(LogicRule(
                    if_question_id=new_questions[if_position].id,
                    condition=r.condition,
                    value=r.value,
                    then_question_id=new_questions[then_position].id,
                ))

    survey.sections.clear()
    session.flush()
    for position, section in enumerate(payload.sections):
        survey.sections.append(SurveySection(
            position=position,
            title=section.title,
            description=section.description,
        ))
    session.add(AuditLog(survey_id=survey.id, action="updated"))

    session.commit()
    session.refresh(survey)
    return survey_to_dict(survey)


@app.delete("/api/surveys/{survey_id}")
def delete_survey(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")
    session.delete(survey)
    session.commit()
    return {"deleted": True}


@app.post("/api/surveys/{survey_id}/publish", response_model=SurveyOut)
def publish_survey(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")
    if not survey.questions:
        raise HTTPException(422, "A survey must have at least one question before publishing")
    survey.status = "PUBLISHED"
    session.add(AuditLog(survey_id=survey.id, action="published"))
    session.commit()
    session.refresh(survey)
    return survey_to_dict(survey)


@app.post("/api/surveys/{survey_id}/unpublish", response_model=SurveyOut)
def unpublish_survey(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")
    survey.status = "DRAFT"
    session.add(AuditLog(survey_id=survey.id, action="unpublished"))
    session.commit()
    session.refresh(survey)
    return survey_to_dict(survey)


@app.post("/api/surveys/{survey_id}/archive", response_model=SurveyOut)
def archive_survey(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")
    survey.status = "ARCHIVED"
    session.add(AuditLog(survey_id=survey.id, action="archived"))
    session.commit()
    session.refresh(survey)
    return survey_to_dict(survey)


@app.get("/api/public/surveys/{public_token}", response_model=SurveyOut)
def get_public_survey(public_token: str, session: Session = Depends(db), _: User = Depends(current_user)):
    survey = session.scalar(select(Survey).where(Survey.public_token == public_token))
    if not survey or survey.status != "PUBLISHED":
        raise HTTPException(404, "Published survey not found")
    return survey_to_dict(survey)


@app.post("/api/public/surveys/{public_token}/responses", response_model=ResponseOut)
def submit_public_response(public_token: str, payload: PublicResponseIn, session: Session = Depends(db), user: User = Depends(current_user)):
    survey = session.scalar(select(Survey).where(Survey.public_token == public_token))
    if not survey or survey.status != "PUBLISHED":
        raise HTTPException(404, "Published survey not found")
    if not survey.allow_multiple_responses:
        existing = session.scalar(select(Response).where(Response.survey_id == survey.id, Response.session_token == str(user.id)))
        if existing:
            raise HTTPException(409, "A response has already been submitted from this session")

    question_map = {question.id: question for question in survey.questions}
    answers = {answer.question_id: answer.value for answer in payload.answers}
    hidden_question_ids: set[int] = set()
    for _ in range(len(survey.logic_rules) + 1):
        changed = False
        for rule in survey.logic_rules:
            trigger = str(answers.get(rule.if_question_id, ""))
            target_visible = trigger == rule.value if rule.condition == "is" else trigger != rule.value
            if not target_visible and rule.then_question_id not in hidden_question_ids:
                hidden_question_ids.add(rule.then_question_id)
                answers.pop(rule.then_question_id, None)
                changed = True
        if not changed:
            break
    for question in survey.questions:
        value = answers.get(question.id)
        if question.required and question.id not in hidden_question_ids and (value is None or (isinstance(value, str) and not value.strip()) or value == []):
            raise HTTPException(422, f"Question '{question.text}' is required")
    invalid_ids = set(answers) - set(question_map)
    if invalid_ids:
        raise HTTPException(422, "Response contains an unknown question")

    response = Response(
        survey_id=survey.id,
        user_id=user.id,
        status="COMPLETED",
        session_token=str(user.id),
        completed_at=datetime.now(timezone.utc),
    )
    response.answers = [ResponseAnswer(question_id=question_id, value=json.dumps(value)) for question_id, value in answers.items()]
    session.add(response)
    session.commit()
    session.refresh(response)
    return response_to_dict(response)


@app.get("/api/surveys/{survey_id}/responses", response_model=list[ResponseOut])
def list_responses(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    if not session.get(Survey, survey_id):
        raise HTTPException(404, "Survey not found")
    responses = session.scalars(select(Response).where(Response.survey_id == survey_id).order_by(Response.id.desc())).all()
    return [response_to_dict(response) for response in responses]


@app.post("/api/responses/{response_id}/assess", response_model=ResponseAssessmentOut)
def assess_response(response_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    response = session.get(Response, response_id)
    if not response:
        raise HTTPException(404, "Response not found")
    if not OPENAI_API_KEY:
        return mock_assess_response(response)
    try:
        return openai_assess_response(response)
    except Exception:
        return mock_assess_response(response)


@app.get("/api/me/responses", response_model=list[ResponseOut])
def my_responses(session: Session = Depends(db), user: User = Depends(current_user)):
    responses = session.scalars(
        select(Response).where(Response.user_id == user.id).order_by(Response.id.desc())
    ).all()
    return [response_to_dict(response) for response in responses]


@app.get("/api/surveys/{survey_id}/responses/export")
def export_responses(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    survey = session.get(Survey, survey_id)
    if not survey:
        raise HTTPException(404, "Survey not found")
    responses = session.scalars(select(Response).where(Response.survey_id == survey_id).order_by(Response.id)).all()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Response ID", "Date", "Status", *[question.text for question in survey.questions]])
    for response in responses:
        values = {answer.question_id: json.loads(answer.value) for answer in response.answers}
        writer.writerow([
            response.id,
            (response.completed_at or response.started_at).isoformat(),
            response.status,
            *[values.get(question.id, "") for question in survey.questions],
        ])
    output.seek(0)
    return StreamingResponse(iter([output.getvalue()]), media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="survey-{survey_id}-responses.csv"'})


@app.get("/api/dashboard", response_model=DashboardOut)
def dashboard(session: Session = Depends(db), _: User = Depends(admin_user)):
    surveys = session.scalars(select(Survey).order_by(Survey.id.desc())).all()
    total_responses = session.scalar(select(func.count(Response.id))) or 0
    completed = session.scalar(select(func.count(Response.id)).where(Response.status == "COMPLETED")) or 0
    response_rows = session.scalars(select(Response).order_by(Response.started_at)).all()
    by_day: dict[str, dict[str, Any]] = {}
    for response in response_rows:
        day = (response.completed_at or response.started_at).date().isoformat()
        entry = by_day.setdefault(day, {"count": 0, "respondents": []})
        entry["count"] += 1
        entry["respondents"].append(response.user.email if response.user else "Anonymous respondent")
    return {
        "total_surveys": len(surveys),
        "draft_surveys": sum(survey.status == "DRAFT" for survey in surveys),
        "published_surveys": sum(survey.status == "PUBLISHED" for survey in surveys),
        "total_responses": total_responses,
        "completion_rate": round((completed / total_responses) * 100, 2) if total_responses else 0,
        "recent_surveys": [survey_to_dict(survey) for survey in surveys[:5]],
        "responses_by_day": [{"date": day, **entry} for day, entry in sorted(by_day.items())],
    }


@app.get("/api/surveys/{survey_id}/analytics", response_model=AnalyticsOut)
def survey_analytics(survey_id: int, session: Session = Depends(db), _: User = Depends(admin_user)):
    if not session.get(Survey, survey_id):
        raise HTTPException(404, "Survey not found")
    responses = session.scalars(select(Response).where(Response.survey_id == survey_id)).all()
    completed = sum(response.status == "COMPLETED" for response in responses)
    ratings = []
    for response in responses:
        for answer in response.answers:
            try:
                value = float(json.loads(answer.value))
                if 1 <= value <= 10:
                    ratings.append(value)
            except (TypeError, ValueError):
                continue
    by_day: dict[str, int] = {}
    for response in responses:
        day = (response.completed_at or response.started_at).date().isoformat()
        by_day[day] = by_day.get(day, 0) + 1
    return {
        "total_responses": len(responses),
        "completed_responses": completed,
        "completion_rate": round((completed / len(responses)) * 100, 2) if responses else 0,
        "average_rating": round(sum(ratings) / len(ratings), 2) if ratings else None,
        "responses_by_day": [{"date": day, "count": count} for day, count in sorted(by_day.items())],
    }


def mock_generate(req: GenerateRequest) -> GenerateResponse:
    topic = req.prompt.strip() or "customer satisfaction"
    count = max(1, min(req.question_count, 10))
    questions = [
        QuestionIn(type="Rating", text=f"How satisfied are you with {topic}?", required=True),
        QuestionIn(type="Single Choice", text="Which area had the greatest impact on your experience?", options=["Staff", "Communication", "Wait time", "Facilities"]),
        QuestionIn(type="Yes / No", text="Would you recommend this service to others?", required=True, options=["Yes", "No"]),
        QuestionIn(type="Paragraph", text="What did you like most about your experience?"),
        QuestionIn(type="Paragraph", text="What could we improve?"),
    ][:count]
    return GenerateResponse(title=f"{topic.title()} Survey", description=f"A survey for {req.audience} in {req.language}.", questions=questions)


def mock_suggest_logic(req: LogicSuggestionRequest) -> LogicSuggestionResponse:
    for index, question in enumerate(req.questions[:-1]):
        if question.options:
            return LogicSuggestionResponse(rules=[LogicSuggestionIn(
                if_question_index=index,
                condition="is",
                value=question.options[0],
                then_question_index=index + 1,
            )])
    return LogicSuggestionResponse(rules=[])


def openai_generate(req: GenerateRequest) -> GenerateResponse:
    client = OpenAI(api_key=OPENAI_API_KEY)
    schema = {
        "type": "object",
        "properties": {
            "title": {"type": "string"},
            "description": {"type": "string"},
            "questions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "type": {"type": "string"},
                        "text": {"type": "string"},
                        "required": {"type": "boolean"},
                        "options": {"type": "array", "items": {"type": "string"}}
                    },
                    "required": ["type", "text", "required", "options"],
                    "additionalProperties": False
                }
            }
        },
        "required": ["title", "description", "questions"],
        "additionalProperties": False
    }
    instruction = f"""
Create a professional survey based on this request:
{req.prompt}

Audience: {req.audience}
Language: {req.language}
Target question count: {req.question_count}

Return only JSON matching the supplied schema.
Use these question types where appropriate:
Single Choice, Multiple Choice, Rating, Yes / No, Dropdown, Short Text,
Paragraph, Number, Date, Net Promoter Score.
Avoid duplicate or leading questions.
"""
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=instruction,
        text={"format": {"type": "json_schema", "name": "survey_definition", "strict": True, "schema": schema}},
    )
    data = json.loads(response.output_text)
    result = GenerateResponse.model_validate(data)
    result.questions = result.questions[: max(1, min(req.question_count, 50))]
    return result


def openai_suggest_logic(req: LogicSuggestionRequest) -> LogicSuggestionResponse:
    client = OpenAI(api_key=OPENAI_API_KEY)
    schema = {
        "type": "object",
        "properties": {
            "rules": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "if_question_index": {"type": "integer", "minimum": 0},
                        "condition": {"type": "string", "enum": ["is", "is not"]},
                        "value": {"type": "string"},
                        "then_question_index": {"type": "integer", "minimum": 0},
                    },
                    "required": ["if_question_index", "condition", "value", "then_question_index"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["rules"],
        "additionalProperties": False,
    }
    question_text = "\n".join(
        f"{index}: [{question.type}] {question.text} options={question.options}"
        for index, question in enumerate(req.questions)
    )
    instruction = f"""
Suggest useful survey branching rules for these questions. Use zero-based question indexes.
Only create rules where the answer value is one of the question's options, and only show a
later question. Prefer a small number of meaningful rules and return an empty list when no
clear branching is appropriate.

Questions:
{question_text}
"""
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=instruction,
        text={"format": {"type": "json_schema", "name": "logic_suggestions", "strict": True, "schema": schema}},
    )
    data = json.loads(response.output_text)
    result = LogicSuggestionResponse.model_validate(data)
    question_count = len(req.questions)
    result.rules = [
        rule for rule in result.rules
        if 0 <= rule.if_question_index < rule.then_question_index < question_count
    ]
    return result


@app.post("/api/ai/generate", response_model=GenerateResponse)
def generate_survey(payload: GenerateRequest, _: User = Depends(admin_user)):
    if not OPENAI_API_KEY:
        return mock_generate(payload)
    try:
        return openai_generate(payload)
    except Exception as exc:
        return mock_generate(payload)


@app.post("/api/ai/suggest-logic", response_model=LogicSuggestionResponse)
def suggest_logic(payload: LogicSuggestionRequest, _: User = Depends(admin_user)):
    if not OPENAI_API_KEY:
        return mock_suggest_logic(payload)
    try:
        return openai_suggest_logic(payload)
    except Exception as exc:
        return mock_suggest_logic(payload)


@app.post("/api/ai/generate-survey", response_model=GenerateResponse)
def generate_survey_alias(payload: GenerateRequest, _: User = Depends(admin_user)):
    return generate_survey(payload)
