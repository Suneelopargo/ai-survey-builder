import json
from datetime import datetime, timezone
from typing import Sequence, Any
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.response import Response, ResponseAnswer
from app.models.survey import Survey


class ResponseRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, response_id: int) -> Response | None:
        return self.session.get(Response, response_id)

    def get_existing_session_response(self, survey_id: int, session_token: str) -> Response | None:
        return self.session.scalar(
            select(Response).where(Response.survey_id == survey_id, Response.session_token == session_token)
        )

    def list_by_survey_id(self, survey_id: int) -> Sequence[Response]:
        return self.session.scalars(
            select(Response).where(Response.survey_id == survey_id).order_by(Response.id.desc())
        ).all()

    def list_by_user_id(self, user_id: int) -> Sequence[Response]:
        return self.session.scalars(
            select(Response).where(Response.user_id == user_id).order_by(Response.id.desc())
        ).all()

    def create(
        self,
        survey_id: int,
        user_id: int,
        session_token: str,
        answers: dict[int, Any],
    ) -> Response:
        response = Response(
            survey_id=survey_id,
            user_id=user_id,
            status="COMPLETED",
            session_token=session_token,
            completed_at=datetime.now(timezone.utc),
        )
        response.answers = [
            ResponseAnswer(question_id=question_id, value=json.dumps(value))
            for question_id, value in answers.items()
        ]
        self.session.add(response)
        self.session.commit()
        self.session.refresh(response)
        return response
