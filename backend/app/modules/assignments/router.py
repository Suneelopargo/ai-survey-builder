from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import admin_user, current_user
from app.models.user import User
from app.models.survey import Survey
from app.modules.assignments.repository import AssignmentRepository
from app.modules.assignments.schemas import AssignmentRequest, AssignmentOut, AssignedSurveyOut
from app.modules.assignments.service import AssignmentService

router = APIRouter(tags=["assignments"])


def get_assignment_service(session: Session = Depends(get_db)) -> AssignmentService:
    return AssignmentService(AssignmentRepository(session))


@router.get("/api/assignments", response_model=list[AssignmentOut])
def list_assignments(
    assignment_service: AssignmentService = Depends(get_assignment_service),
    _: User = Depends(admin_user),
):
    return assignment_service.list_assignments()


@router.post("/api/assignments", response_model=AssignmentOut)
def assign_survey(
    payload: AssignmentRequest,
    assignment_service: AssignmentService = Depends(get_assignment_service),
    session: Session = Depends(get_db),
    _: User = Depends(admin_user),
):
    user = session.get(User, payload.user_id)
    survey = session.get(Survey, payload.survey_id)
    return assignment_service.assign_survey(payload, user, survey)


@router.delete("/api/assignments/{assignment_id}")
def unassign_survey(
    assignment_id: int,
    assignment_service: AssignmentService = Depends(get_assignment_service),
    _: User = Depends(admin_user),
):
    return assignment_service.unassign_survey(assignment_id)


@router.get("/api/me/assigned-surveys", response_model=list[AssignedSurveyOut])
def my_assigned_surveys(
    assignment_service: AssignmentService = Depends(get_assignment_service),
    user: User = Depends(current_user),
):
    return assignment_service.my_assigned_surveys(user.id)
