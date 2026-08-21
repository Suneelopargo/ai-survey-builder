from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select

from app.core.config import settings
from app.core.database import SessionLocal, get_db, db, engine
from app.core.security import password_hash, create_access_token, current_user, admin_user, bearer
from app.core.middleware import CorrelationIdMiddleware
from app.core.exceptions import register_exception_handlers
from app.core.logging import logger

# Models re-export for Alembic and backward compatibility
from app.models import (
    Base,
    User,
    Survey,
    Question,
    LogicRule,
    SurveySection,
    SurveyAssignment,
    Response,
    ResponseAnswer,
    AuditLog,
)

# Schemas re-export for backward compatibility
from app.modules.auth.schemas import RegisterRequest, LoginRequest, UserOut, TokenOut
from app.modules.surveys.schemas import (
    QuestionIn,
    QuestionOut,
    LogicRuleIn,
    LogicRuleOut,
    SectionIn,
    SectionOut,
    SurveyCreate,
    SurveyUpdate,
    SurveyOut,
)
from app.modules.assignments.schemas import AssignmentRequest, AssignmentOut, AssignedSurveyOut
from app.modules.responses.schemas import ResponseAnswerIn, PublicResponseIn, ResponseAnswerOut, ResponseOut
from app.modules.analytics.schemas import DashboardOut, AnalyticsOut
from app.modules.ai.schemas import (
    GenerateRequest,
    GenerateResponse,
    LogicSuggestionIn,
    LogicSuggestionRequest,
    LogicSuggestionResponse,
    ResponseAssessmentOut,
    ResponseAssessmentRequest,
)

# AI providers & helpers re-export
from app.modules.ai.provider import MockAIProvider
from app.modules.surveys.service import survey_to_dict
from app.modules.responses.service import response_to_dict
from app.modules.assignments.service import assignment_to_dict

_mock_ai = MockAIProvider()
mock_generate = _mock_ai.generate_survey
mock_suggest_logic = _mock_ai.suggest_logic
mock_assess_response = _mock_ai.assess_response

# Routers
from app.modules.auth.router import router as auth_router
from app.modules.surveys.router import router as surveys_router
from app.modules.assignments.router import router as assignments_router
from app.modules.responses.router import router as responses_router
from app.modules.analytics.router import router as analytics_router
from app.modules.ai.router import router as ai_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.ADMIN_EMAIL and settings.ADMIN_PASSWORD:
        session = SessionLocal()
        try:
            admin_email = settings.ADMIN_EMAIL.lower()
            if not session.scalar(select(User).where(User.email == admin_email)):
                logger.info(f"Bootstrapping administrator account: {admin_email}")
                session.add(
                    User(
                        email=admin_email,
                        password_hash=password_hash.hash(settings.ADMIN_PASSWORD),
                        role="ADMIN",
                    )
                )
                session.commit()
        finally:
            session.close()
    yield


app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

# Middlewares
app.add_middleware(CorrelationIdMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Exception handlers
register_exception_handlers(app)


# Health check endpoint
@app.get("/api/health")
def health():
    return {"status": "UP"}


# Register domain routers
app.include_router(auth_router)
app.include_router(surveys_router)
app.include_router(assignments_router)
app.include_router(responses_router)
app.include_router(analytics_router)
app.include_router(ai_router)
