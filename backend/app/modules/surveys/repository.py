import json
from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.survey import Survey, Question, LogicRule, SurveySection
from app.models.audit import AuditLog
from app.modules.surveys.schemas import SurveyCreate, SurveyUpdate


class SurveyRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, survey_id: int) -> Survey | None:
        return self.session.get(Survey, survey_id)

    def get_by_public_token(self, public_token: str) -> Survey | None:
        return self.session.scalar(select(Survey).where(Survey.public_token == public_token))

    def list_all(self) -> Sequence[Survey]:
        return self.session.scalars(select(Survey).order_by(Survey.id.desc())).all()

    def create(self, payload: SurveyCreate) -> Survey:
        survey = Survey(title=payload.title, description=payload.description)
        self.session.add(survey)
        self.session.flush()

        for position, q in enumerate(payload.questions):
            self.session.add(
                Question(
                    survey_id=survey.id,
                    position=position,
                    type=q.type,
                    text=q.text,
                    required=q.required,
                    options_json=json.dumps(q.options),
                )
            )
        for position, section in enumerate(payload.sections):
            self.session.add(
                SurveySection(
                    survey_id=survey.id,
                    position=position,
                    title=section.title,
                    description=section.description,
                )
            )
        self.session.add(AuditLog(survey_id=survey.id, action="created"))
        self.session.commit()
        self.session.refresh(survey)
        return survey

    def update(self, survey: Survey, payload: SurveyUpdate) -> Survey:
        old_question_positions = {question.id: question.position for question in survey.questions}
        survey.title = payload.title
        survey.description = payload.description
        survey.status = payload.status
        survey.anonymous_responses = payload.anonymous_responses
        survey.allow_multiple_responses = payload.allow_multiple_responses
        survey.show_progress_bar = payload.show_progress_bar
        survey.thank_you_message = payload.thank_you_message

        survey.questions.clear()
        self.session.flush()

        for position, q in enumerate(payload.questions):
            survey.questions.append(
                Question(
                    position=position,
                    type=q.type,
                    text=q.text,
                    required=q.required,
                    options_json=json.dumps(q.options),
                )
            )

        survey.logic_rules.clear()
        self.session.flush()

        new_questions = list(survey.questions)
        for r in payload.logic_rules:
            if (
                r.if_question_id != r.then_question_id
                and r.if_question_id in old_question_positions
                and r.then_question_id in old_question_positions
            ):
                if_position = old_question_positions[r.if_question_id]
                then_position = old_question_positions[r.then_question_id]
                if if_position < len(new_questions) and then_position < len(new_questions):
                    survey.logic_rules.append(
                        LogicRule(
                            if_question_id=new_questions[if_position].id,
                            condition=r.condition,
                            value=r.value,
                            then_question_id=new_questions[then_position].id,
                        )
                    )

        survey.sections.clear()
        self.session.flush()
        for position, section in enumerate(payload.sections):
            survey.sections.append(
                SurveySection(
                    position=position,
                    title=section.title,
                    description=section.description,
                )
            )
        self.session.add(AuditLog(survey_id=survey.id, action="updated"))
        self.session.commit()
        self.session.refresh(survey)
        return survey

    def delete(self, survey: Survey) -> None:
        self.session.delete(survey)
        self.session.commit()

    def record_audit(self, survey_id: int, action: str) -> None:
        self.session.add(AuditLog(survey_id=survey_id, action=action))
        self.session.commit()
