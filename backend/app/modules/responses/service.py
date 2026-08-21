import json
from typing import Any
from fastapi import HTTPException

from app.models.response import Response
from app.models.survey import Survey
from app.models.user import User
from app.modules.responses.repository import ResponseRepository
from app.modules.responses.schemas import PublicResponseIn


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
            {
                "id": answer.id,
                "question_id": answer.question_id,
                "question_text": answer.question.text if answer.question else None,
                "value": json.loads(answer.value),
            }
            for answer in response.answers
        ],
    }


class ResponseService:
    def __init__(self, response_repo: ResponseRepository):
        self.response_repo = response_repo

    def submit_public_response(
        self,
        survey: Survey | None,
        payload: PublicResponseIn,
        user: User,
    ) -> dict[str, Any]:
        if not survey or survey.status != "PUBLISHED":
            raise HTTPException(404, "Published survey not found")

        if not survey.allow_multiple_responses:
            existing = self.response_repo.get_existing_session_response(survey.id, str(user.id))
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
            if (
                question.required
                and question.id not in hidden_question_ids
                and (value is None or (isinstance(value, str) and not value.strip()) or value == [])
            ):
                raise HTTPException(422, f"Question '{question.text}' is required")

        invalid_ids = set(answers) - set(question_map)
        if invalid_ids:
            raise HTTPException(422, "Response contains an unknown question")

        response = self.response_repo.create(
            survey_id=survey.id,
            user_id=user.id,
            session_token=str(user.id),
            answers=answers,
        )
        return response_to_dict(response)

    def list_responses_for_survey(self, survey_id: int, survey_exists: bool) -> list[dict[str, Any]]:
        if not survey_exists:
            raise HTTPException(404, "Survey not found")
        responses = self.response_repo.list_by_survey_id(survey_id)
        return [response_to_dict(response) for response in responses]

    def list_my_responses(self, user_id: int) -> list[dict[str, Any]]:
        responses = self.response_repo.list_by_user_id(user_id)
        return [response_to_dict(response) for response in responses]
