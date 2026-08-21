from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.assignment import SurveyAssignment
from app.models.survey import Survey
from app.models.user import User
from app.models.response import Response


class AssignmentRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, assignment_id: int) -> SurveyAssignment | None:
        return self.session.get(SurveyAssignment, assignment_id)

    def get_by_user_and_survey(self, user_id: int, survey_id: int) -> SurveyAssignment | None:
        return self.session.scalar(
            select(SurveyAssignment).where(
                SurveyAssignment.user_id == user_id, SurveyAssignment.survey_id == survey_id
            )
        )

    def list_all(self) -> Sequence[SurveyAssignment]:
        return self.session.scalars(
            select(SurveyAssignment)
            .join(SurveyAssignment.user)
            .join(SurveyAssignment.survey)
            .order_by(SurveyAssignment.id.desc())
        ).all()

    def list_by_user(self, user_id: int) -> Sequence[SurveyAssignment]:
        return self.session.scalars(
            select(SurveyAssignment)
            .join(SurveyAssignment.survey)
            .where(SurveyAssignment.user_id == user_id, Survey.status == "PUBLISHED")
            .order_by(SurveyAssignment.id.desc())
        ).all()

    def get_completed_survey_ids_for_user(self, user_id: int) -> set[int]:
        return set(
            self.session.scalars(
                select(Response.survey_id).where(Response.user_id == user_id, Response.status == "COMPLETED")
            ).all()
        )

    def create(self, user_id: int, survey_id: int) -> SurveyAssignment:
        assignment = SurveyAssignment(user_id=user_id, survey_id=survey_id)
        self.session.add(assignment)
        self.session.commit()
        self.session.refresh(assignment)
        return assignment

    def delete(self, assignment: SurveyAssignment) -> None:
        self.session.delete(assignment)
        self.session.commit()
