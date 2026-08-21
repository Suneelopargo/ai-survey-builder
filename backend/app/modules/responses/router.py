from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.core.database import get_db
from app.core.security import admin_user, current_user
from app.models.user import User
from app.models.survey import Survey
from app.modules.responses.repository import ResponseRepository
from app.modules.responses.schemas import PublicResponseIn, ResponseOut
from app.modules.responses.service import ResponseService

router = APIRouter(tags=["responses"])


def get_response_service(session: Session = Depends(get_db)) -> ResponseService:
    return ResponseService(ResponseRepository(session))


@router.post("/api/public/surveys/{public_token}/responses", response_model=ResponseOut)
def submit_public_response(
    public_token: str,
    payload: PublicResponseIn,
    response_service: ResponseService = Depends(get_response_service),
    session: Session = Depends(get_db),
    user: User = Depends(current_user),
):
    survey = session.scalar(select(Survey).where(Survey.public_token == public_token))
    return response_service.submit_public_response(survey, payload, user)


@router.get("/api/surveys/{survey_id}/responses", response_model=list[ResponseOut])
def list_responses(
    survey_id: int,
    response_service: ResponseService = Depends(get_response_service),
    session: Session = Depends(get_db),
    _: User = Depends(admin_user),
):
    survey_exists = session.get(Survey, survey_id) is not None
    return response_service.list_responses_for_survey(survey_id, survey_exists)


@router.get("/api/me/responses", response_model=list[ResponseOut])
def my_responses(
    response_service: ResponseService = Depends(get_response_service),
    user: User = Depends(current_user),
):
    return response_service.list_my_responses(user.id)
