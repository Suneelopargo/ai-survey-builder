from app.main import GenerateRequest, LogicSuggestionRequest, mock_generate


def test_mock_generation_is_deterministic_and_respects_count():
    result = mock_generate(GenerateRequest(prompt="patient recovery", question_count=3))
    assert result.title == "Patient Recovery Survey"
    assert len(result.questions) == 3
    assert result.questions[0].required is True


def test_logic_request_accepts_question_payload():
    request = LogicSuggestionRequest(questions=[])
    assert request.questions == []
