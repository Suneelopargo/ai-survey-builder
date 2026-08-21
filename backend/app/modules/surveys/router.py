from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import admin_user, current_user
from app.models.user import User
from app.modules.surveys.repository import SurveyRepository
from app.modules.surveys.schemas import SurveyCreate, SurveyUpdate, SurveyOut
from app.modules.surveys.service import SurveyService

router = APIRouter(tags=["surveys"])


def get_survey_service(session: Session = Depends(get_db)) -> SurveyService:
    return SurveyService(SurveyRepository(session))


@router.get("/api/surveys", response_model=list[SurveyOut])
def list_surveys(
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.list_surveys()


@router.get("/api/surveys/{survey_id}", response_model=SurveyOut)
def get_survey(
    survey_id: int,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.get_survey(survey_id)


@router.post("/api/surveys", response_model=SurveyOut)
def create_survey(
    payload: SurveyCreate,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.create_survey(payload)


@router.put("/api/surveys/{survey_id}", response_model=SurveyOut)
def update_survey(
    survey_id: int,
    payload: SurveyUpdate,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.update_survey(survey_id, payload)


@router.delete("/api/surveys/{survey_id}")
def delete_survey(
    survey_id: int,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.delete_survey(survey_id)


@router.post("/api/surveys/{survey_id}/publish", response_model=SurveyOut)
def publish_survey(
    survey_id: int,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.publish_survey(survey_id)


@router.post("/api/surveys/{survey_id}/unpublish", response_model=SurveyOut)
def unpublish_survey(
    survey_id: int,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.unpublish_survey(survey_id)


@router.post("/api/surveys/{survey_id}/archive", response_model=SurveyOut)
def archive_survey(
    survey_id: int,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(admin_user),
):
    return survey_service.archive_survey(survey_id)


@router.get("/api/public/surveys/{public_token}", response_model=SurveyOut)
def get_public_survey(
    public_token: str,
    survey_service: SurveyService = Depends(get_survey_service),
    _: User = Depends(current_user),
):
    return survey_service.get_public_survey(public_token)
