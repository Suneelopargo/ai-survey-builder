import abc
import json
from openai import OpenAI

from app.models.response import Response
from app.modules.surveys.schemas import QuestionIn
from app.modules.ai.schemas import (
    GenerateRequest,
    GenerateResponse,
    LogicSuggestionRequest,
    LogicSuggestionResponse,
    LogicSuggestionIn,
    ResponseAssessmentOut,
)
from app.modules.ai.prompts import (
    SURVEY_GENERATION_SCHEMA,
    LOGIC_SUGGESTION_SCHEMA,
    RESPONSE_ASSESSMENT_SCHEMA,
)


class AIProvider(abc.ABC):
    @abc.abstractmethod
    def generate_survey(self, req: GenerateRequest) -> GenerateResponse:
        pass

    @abc.abstractmethod
    def suggest_logic(self, req: LogicSuggestionRequest) -> LogicSuggestionResponse:
        pass

    @abc.abstractmethod
    def assess_response(self, response: Response) -> ResponseAssessmentOut:
        pass


class MockAIProvider(AIProvider):
    def generate_survey(self, req: GenerateRequest) -> GenerateResponse:
        topic = req.prompt.strip() or "customer satisfaction"
        count = max(1, min(req.question_count, 10))
        questions = [
            QuestionIn(type="Rating", text=f"How satisfied are you with {topic}?", required=True),
            QuestionIn(
                type="Single Choice",
                text="Which area had the greatest impact on your experience?",
                options=["Staff", "Communication", "Wait time", "Facilities"],
            ),
            QuestionIn(
                type="Yes / No",
                text="Would you recommend this service to others?",
                required=True,
                options=["Yes", "No"],
            ),
            QuestionIn(type="Paragraph", text="What did you like most about your experience?"),
            QuestionIn(type="Paragraph", text="What could we improve?"),
        ][:count]
        return GenerateResponse(
            title=f"{topic.title()} Survey",
            description=f"A survey for {req.audience} in {req.language}.",
            questions=questions,
        )

    def suggest_logic(self, req: LogicSuggestionRequest) -> LogicSuggestionResponse:
        for index, question in enumerate(req.questions[:-1]):
            if question.options:
                return LogicSuggestionResponse(
                    rules=[
                        LogicSuggestionIn(
                            if_question_index=index,
                            condition="is",
                            value=question.options[0],
                            then_question_index=index + 1,
                        )
                    ]
                )
        return LogicSuggestionResponse(rules=[])

    def assess_response(self, response: Response) -> ResponseAssessmentOut:
        answer_text = " ".join(str(json.loads(answer.value)) for answer in response.answers).lower()
        concern_words = ("poor", "bad", "difficult", "no", "never", "severe", "high", "pain", "smoking")
        concern_count = sum(answer_text.count(word) for word in concern_words)
        score = max(15, min(95, 35 + concern_count * 8))
        severity = "Low" if score < 40 else "Moderate" if score < 70 else "High"
        return ResponseAssessmentOut(
            score=score,
            severity=severity,
            current_status="Needs review" if severity != "Low" else "Generally stable",
            summary="The response was reviewed against the survey answers and flagged areas that may need follow-up.",
            contributing_factors=[
                "Answer patterns indicate areas requiring attention."
                if concern_count
                else "No strong concern pattern detected in the submitted answers."
            ],
            recommended_follow_up=[
                "Review the individual answers with the appropriate care team.",
                "Contact the respondent for clarification where needed.",
            ],
            disclaimer="AI-assisted screening only. This is not a medical diagnosis or clinical decision.",
        )


class OpenAIProvider(AIProvider):
    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate_survey(self, req: GenerateRequest) -> GenerateResponse:
        instruction = f"""
Create a professional survey based on this request:
{req.prompt}

Audience: {req.audience}
Language: {req.language}
Target question count: {req.question_count}

Return only JSON matching the supplied schema.
Use these question types where appropriate:
Single Choice, Multiple Choice, Rating, Yes / No, Dropdown, Short Text,
Paragraph, Number, Date, Net Promoter Score.
Avoid duplicate or leading questions.
"""
        response = self.client.responses.create(
            model=self.model,
            input=instruction,
            text={"format": {"type": "json_schema", "name": "survey_definition", "strict": True, "schema": SURVEY_GENERATION_SCHEMA}},
        )
        data = json.loads(response.output_text)
        result = GenerateResponse.model_validate(data)
        result.questions = result.questions[: max(1, min(req.question_count, 50))]
        return result

    def suggest_logic(self, req: LogicSuggestionRequest) -> LogicSuggestionResponse:
        question_text = "\n".join(
            f"{index}: [{question.type}] {question.text} options={question.options}"
            for index, question in enumerate(req.questions)
        )
        instruction = f"""
Suggest useful survey branching rules for these questions. Use zero-based question indexes.
Only create rules where the answer value is one of the question's options, and only show a
later question. Prefer a small number of meaningful rules and return an empty list when no
clear branching is appropriate.

Questions:
{question_text}
"""
        response = self.client.responses.create(
            model=self.model,
            input=instruction,
            text={"format": {"type": "json_schema", "name": "logic_suggestions", "strict": True, "schema": LOGIC_SUGGESTION_SCHEMA}},
        )
        data = json.loads(response.output_text)
        result = LogicSuggestionResponse.model_validate(data)
        question_count = len(req.questions)
        result.rules = [
            rule for rule in result.rules
            if 0 <= rule.if_question_index < rule.then_question_index < question_count
        ]
        return result

    def assess_response(self, response: Response) -> ResponseAssessmentOut:
        survey_context = "\n".join(
            f"Q: {answer.question.text}\nA: {json.loads(answer.value)}"
            for answer in response.answers
            if answer.question
        )
        instruction = f"""
Review this survey response for operational follow-up only. Compare the answers with the question context.
Do not diagnose, infer a disease, or recommend treatment. Return a transparent 0-100 concern score,
Low/Moderate/High severity band, current status, concise summary, evidence-based contributing factors,
and non-clinical follow-up suggestions. Mention uncertainty where answers are incomplete.

Survey response:
{survey_context}
"""
        result = self.client.responses.create(
            model=self.model,
            input=instruction,
            text={"format": {"type": "json_schema", "name": "response_assessment", "strict": True, "schema": RESPONSE_ASSESSMENT_SCHEMA}},
        )
        return ResponseAssessmentOut.model_validate(json.loads(result.output_text))
