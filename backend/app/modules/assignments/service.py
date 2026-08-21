from typing import Any
from fastapi import HTTPException

from app.models.assignment import SurveyAssignment
from app.models.user import User
from app.models.survey import Survey
from app.modules.assignments.repository import AssignmentRepository
from app.modules.assignments.schemas import AssignmentRequest


def assignment_to_dict(assignment: SurveyAssignment) -> dict[str, Any]:
    return {
        "id": assignment.id,
        "user_id": assignment.user_id,
        "user_email": assignment.user.email if assignment.user else "",
        "survey_id": assignment.survey_id,
        "survey_title": assignment.survey.title if assignment.survey else "",
        "survey_status": assignment.survey.status if assignment.survey else "",
        "assigned_at": assignment.assigned_at,
    }


class AssignmentService:
    def __init__(self, assignment_repo: AssignmentRepository):
        self.assignment_repo = assignment_repo

    def list_assignments(self) -> list[dict[str, Any]]:
        assignments = self.assignment_repo.list_all()
        return [assignment_to_dict(a) for a in assignments]

    def assign_survey(self, payload: AssignmentRequest, user: User | None, survey: Survey | None) -> dict[str, Any]:
        if not user or user.role != "USER":
            raise HTTPException(404, "Respondent not found")
        if not survey:
            raise HTTPException(404, "Survey not found")
        if survey.status != "PUBLISHED":
            raise HTTPException(422, "Only published surveys can be assigned")

        existing = self.assignment_repo.get_by_user_and_survey(user.id, survey.id)
        if existing:
            return assignment_to_dict(existing)

        assignment = self.assignment_repo.create(user.id, survey.id)
        return assignment_to_dict(assignment)

    def unassign_survey(self, assignment_id: int) -> dict[str, bool]:
        assignment = self.assignment_repo.get_by_id(assignment_id)
        if not assignment:
            raise HTTPException(404, "Assignment not found")
        self.assignment_repo.delete(assignment)
        return {"deleted": True}

    def my_assigned_surveys(self, user_id: int) -> list[dict[str, Any]]:
        assignments = self.assignment_repo.list_by_user(user_id)
        completed_ids = self.assignment_repo.get_completed_survey_ids_for_user(user_id)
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
