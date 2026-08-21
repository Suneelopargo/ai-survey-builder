from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import admin_user
from app.models.user import User
from app.modules.analytics.schemas import DashboardOut, AnalyticsOut
from app.modules.analytics.service import AnalyticsService

router = APIRouter(tags=["analytics"])


def get_analytics_service(session: Session = Depends(get_db)) -> AnalyticsService:
    return AnalyticsService(session)


@router.get("/api/dashboard", response_model=DashboardOut)
def dashboard(
    analytics_service: AnalyticsService = Depends(get_analytics_service),
    _: User = Depends(admin_user),
):
    return analytics_service.get_dashboard()


@router.get("/api/surveys/{survey_id}/analytics", response_model=AnalyticsOut)
def survey_analytics(
    survey_id: int,
    analytics_service: AnalyticsService = Depends(get_analytics_service),
    _: User = Depends(admin_user),
):
    return analytics_service.get_survey_analytics(survey_id)


@router.get("/api/surveys/{survey_id}/responses/export")
def export_responses(
    survey_id: int,
    analytics_service: AnalyticsService = Depends(get_analytics_service),
    _: User = Depends(admin_user),
):
    return analytics_service.export_responses_csv(survey_id)
