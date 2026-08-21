import csv
import io
import json
from typing import Any
from fastapi import HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.survey import Survey
from app.models.response import Response
from app.modules.surveys.service import survey_to_dict


class AnalyticsService:
    def __init__(self, session: Session):
        self.session = session

    def get_dashboard(self) -> dict[str, Any]:
        surveys = self.session.scalars(select(Survey).order_by(Survey.id.desc())).all()
        total_responses = self.session.scalar(select(func.count(Response.id))) or 0
        completed = self.session.scalar(select(func.count(Response.id)).where(Response.status == "COMPLETED")) or 0
        response_rows = self.session.scalars(select(Response).order_by(Response.started_at)).all()
        
        by_day: dict[str, dict[str, Any]] = {}
        for response in response_rows:
            day = (response.completed_at or response.started_at).date().isoformat()
            entry = by_day.setdefault(day, {"count": 0, "respondents": []})
            entry["count"] += 1
            entry["respondents"].append(response.user.email if response.user else "Anonymous respondent")
            
        return {
            "total_surveys": len(surveys),
            "draft_surveys": sum(survey.status == "DRAFT" for survey in surveys),
            "published_surveys": sum(survey.status == "PUBLISHED" for survey in surveys),
            "total_responses": total_responses,
            "completion_rate": round((completed / total_responses) * 100, 2) if total_responses else 0,
            "recent_surveys": [survey_to_dict(survey) for survey in surveys[:5]],
            "responses_by_day": [{"date": day, **entry} for day, entry in sorted(by_day.items())],
        }

    def get_survey_analytics(self, survey_id: int) -> dict[str, Any]:
        if not self.session.get(Survey, survey_id):
            raise HTTPException(404, "Survey not found")
        responses = self.session.scalars(select(Response).where(Response.survey_id == survey_id)).all()
        completed = sum(response.status == "COMPLETED" for response in responses)
        ratings = []
        for response in responses:
            for answer in response.answers:
                try:
                    value = float(json.loads(answer.value))
                    if 1 <= value <= 10:
                        ratings.append(value)
                except (TypeError, ValueError):
                    continue
        by_day: dict[str, int] = {}
        for response in responses:
            day = (response.completed_at or response.started_at).date().isoformat()
            by_day[day] = by_day.get(day, 0) + 1
        return {
            "total_responses": len(responses),
            "completed_responses": completed,
            "completion_rate": round((completed / len(responses)) * 100, 2) if responses else 0,
            "average_rating": round(sum(ratings) / len(ratings), 2) if ratings else None,
            "responses_by_day": [{"date": day, "count": count} for day, count in sorted(by_day.items())],
        }

    def export_responses_csv(self, survey_id: int) -> StreamingResponse:
        survey = self.session.get(Survey, survey_id)
        if not survey:
            raise HTTPException(404, "Survey not found")
        responses = self.session.scalars(
            select(Response).where(Response.survey_id == survey_id).order_by(Response.id)
        ).all()
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Response ID", "Date", "Status", *[question.text for question in survey.questions]])
        for response in responses:
            values = {answer.question_id: json.loads(answer.value) for answer in response.answers}
            writer.writerow([
                response.id,
                (response.completed_at or response.started_at).isoformat(),
                response.status,
                *[values.get(question.id, "") for question in survey.questions],
            ])
        output.seek(0)
        return StreamingResponse(
            iter([output.getvalue()]),
            media_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="survey-{survey_id}-responses.csv"'},
        )
