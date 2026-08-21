from app.core.config import settings
from app.core.logging import logger
from app.models.response import Response
from app.modules.ai.schemas import (
    GenerateRequest,
    GenerateResponse,
    LogicSuggestionRequest,
    LogicSuggestionResponse,
    ResponseAssessmentOut,
)
from app.modules.ai.provider import AIProvider, MockAIProvider, OpenAIProvider


class AIService:
    def __init__(self, provider: AIProvider | None = None):
        if provider is not None:
            self.provider = provider
        elif settings.OPENAI_API_KEY:
            self.provider = OpenAIProvider(api_key=settings.OPENAI_API_KEY, model=settings.OPENAI_MODEL)
        else:
            self.provider = MockAIProvider()
        self.mock_provider = MockAIProvider()

    def generate_survey(self, req: GenerateRequest) -> GenerateResponse:
        if isinstance(self.provider, MockAIProvider):
            return self.mock_provider.generate_survey(req)
        try:
            return self.provider.generate_survey(req)
        except Exception as exc:
            logger.warning(f"OpenAI survey generation failed, falling back to mock: {exc}")
            return self.mock_provider.generate_survey(req)

    def suggest_logic(self, req: LogicSuggestionRequest) -> LogicSuggestionResponse:
        if isinstance(self.provider, MockAIProvider):
            return self.mock_provider.suggest_logic(req)
        try:
            return self.provider.suggest_logic(req)
        except Exception as exc:
            logger.warning(f"OpenAI logic suggestion failed, falling back to mock: {exc}")
            return self.mock_provider.suggest_logic(req)

    def assess_response(self, response: Response) -> ResponseAssessmentOut:
        if isinstance(self.provider, MockAIProvider):
            return self.mock_provider.assess_response(response)
        try:
            return self.provider.assess_response(response)
        except Exception as exc:
            logger.warning(f"OpenAI response assessment failed, falling back to mock: {exc}")
            return self.mock_provider.assess_response(response)
