import json
from typing import Any
from fastapi import HTTPException

from app.models.survey import Survey
from app.modules.surveys.repository import SurveyRepository
from app.modules.surveys.schemas import SurveyCreate, SurveyUpdate


def survey_to_dict(s: Survey) -> dict[str, Any]:
    return {
        "id": s.id,
        "title": s.title,
        "description": s.description,
        "status": s.status,
        "anonymous_responses": s.anonymous_responses,
        "allow_multiple_responses": s.allow_multiple_responses,
        "show_progress_bar": s.show_progress_bar,
        "thank_you_message": s.thank_you_message,
        "public_token": s.public_token,
        "created_at": s.created_at,
        "updated_at": s.updated_at,
        "questions": [
            {
                "id": q.id,
                "position": q.position,
                "type": q.type,
                "text": q.text,
                "required": q.required,
                "options": json.loads(q.options_json or "[]"),
            }
            for q in s.questions
        ],
        "logic_rules": [
            {
                "id": r.id,
                "if_question_id": r.if_question_id,
                "condition": r.condition,
                "value": r.value,
                "then_question_id": r.then_question_id,
            }
            for r in s.logic_rules
        ],
        "sections": [
            {"id": section.id, "position": section.position, "title": section.title, "description": section.description}
            for section in s.sections
        ],
    }


class SurveyService:
    def __init__(self, survey_repo: SurveyRepository):
        self.survey_repo = survey_repo

    def list_surveys(self) -> list[dict[str, Any]]:
        surveys = self.survey_repo.list_all()
        return [survey_to_dict(s) for s in surveys]

    def get_survey(self, survey_id: int) -> dict[str, Any]:
        survey = self.survey_repo.get_by_id(survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        return survey_to_dict(survey)

    def create_survey(self, payload: SurveyCreate) -> dict[str, Any]:
        survey = self.survey_repo.create(payload)
        return survey_to_dict(survey)

    def update_survey(self, survey_id: int, payload: SurveyUpdate) -> dict[str, Any]:
        survey = self.survey_repo.get_by_id(survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        updated = self.survey_repo.update(survey, payload)
        return survey_to_dict(updated)

    def delete_survey(self, survey_id: int) -> dict[str, bool]:
        survey = self.survey_repo.get_by_id(survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        self.survey_repo.delete(survey)
        return {"deleted": True}

    def publish_survey(self, survey_id: int) -> dict[str, Any]:
        survey = self.survey_repo.get_by_id(survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        if not survey.questions:
            raise HTTPException(422, "A survey must have at least one question before publishing")
        survey.status = "PUBLISHED"
        self.survey_repo.record_audit(survey_id, "published")
        return survey_to_dict(survey)

    def unpublish_survey(self, survey_id: int) -> dict[str, Any]:
        survey = self.survey_repo.get_by_id(survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        survey.status = "DRAFT"
        self.survey_repo.record_audit(survey_id, "unpublished")
        return survey_to_dict(survey)

    def archive_survey(self, survey_id: int) -> dict[str, Any]:
        survey = self.survey_repo.get_by_id(survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        survey.status = "ARCHIVED"
        self.survey_repo.record_audit(survey_id, "archived")
        return survey_to_dict(survey)

    def get_public_survey(self, public_token: str) -> dict[str, Any]:
        survey = self.survey_repo.get_by_public_token(public_token)
        if not survey or survey.status != "PUBLISHED":
            raise HTTPException(404, "Published survey not found")
        return survey_to_dict(survey)
