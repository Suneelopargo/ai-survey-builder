from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import admin_user
from app.models.user import User
from app.models.response import Response
from app.modules.ai.schemas import (
    GenerateRequest,
    GenerateResponse,
    LogicSuggestionRequest,
    LogicSuggestionResponse,
    ResponseAssessmentOut,
)
from app.modules.ai.service import AIService

router = APIRouter(tags=["ai"])

_ai_service_instance = AIService()


def get_ai_service() -> AIService:
    return _ai_service_instance


@router.post("/api/ai/generate", response_model=GenerateResponse)
def generate_survey(
    payload: GenerateRequest,
    ai_service: AIService = Depends(get_ai_service),
    _: User = Depends(admin_user),
):
    return ai_service.generate_survey(payload)


@router.post("/api/ai/suggest-logic", response_model=LogicSuggestionResponse)
def suggest_logic(
    payload: LogicSuggestionRequest,
    ai_service: AIService = Depends(get_ai_service),
    _: User = Depends(admin_user),
):
    return ai_service.suggest_logic(payload)


@router.post("/api/ai/generate-survey", response_model=GenerateResponse)
def generate_survey_alias(
    payload: GenerateRequest,
    ai_service: AIService = Depends(get_ai_service),
    user: User = Depends(admin_user),
):
    return generate_survey(payload, ai_service, user)


@router.post("/api/responses/{response_id}/assess", response_model=ResponseAssessmentOut)
def assess_response(
    response_id: int,
    session: Session = Depends(get_db),
    ai_service: AIService = Depends(get_ai_service),
    _: User = Depends(admin_user),
):
    from fastapi import HTTPException
    response = session.get(Response, response_id)
    if not response:
        raise HTTPException(404, "Response not found")
    return ai_service.assess_response(response)
