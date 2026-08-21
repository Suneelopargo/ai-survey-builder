from app.main import GenerateRequest, LogicSuggestionRequest, mock_generate, mock_suggest_logic


def test_mock_generation_is_deterministic_and_respects_count():
    result = mock_generate(GenerateRequest(prompt="patient recovery", question_count=3))
    assert result.title == "Patient Recovery Survey"
    assert len(result.questions) == 3
    assert result.questions[0].required is True


def test_mock_logic_suggestion():
    from app.main import QuestionIn
    questions = [
        QuestionIn(type="Single Choice", text="Choice Q", options=["Opt 1", "Opt 2"]),
        QuestionIn(type="Short Text", text="Follow up", options=[]),
    ]
    res = mock_suggest_logic(LogicSuggestionRequest(questions=questions))
    assert len(res.rules) == 1
    assert res.rules[0].if_question_index == 0
    assert res.rules[0].then_question_index == 1
    assert res.rules[0].value == "Opt 1"


def test_ai_generate_api_endpoint(client, admin_user_and_token):
    headers = admin_user_and_token["headers"]
    res = client.post(
        "/api/ai/generate",
        json={"prompt": "Employee Satisfaction", "question_count": 5},
        headers=headers,
    )
    assert res.status_code == 200
    data = res.json()
    assert "title" in data
    assert "questions" in data
    assert len(data["questions"]) > 0


def test_ai_suggest_logic_api_endpoint(client, admin_user_and_token):
    headers = admin_user_and_token["headers"]
    res = client.post(
        "/api/ai/suggest-logic",
        json={
            "questions": [
                {"type": "Yes / No", "text": "Do you agree?", "required": True, "options": ["Yes", "No"]},
                {"type": "Paragraph", "text": "Why?", "required": False, "options": []},
            ]
        },
        headers=headers,
    )
    assert res.status_code == 200
    data = res.json()
    assert "rules" in data


def test_ai_assess_response_api_endpoint(client, admin_user_and_token, regular_user_and_token):
    admin_headers = admin_user_and_token["headers"]
    user_headers = regular_user_and_token["headers"]

    # Create survey & submit response
    survey_res = client.post(
        "/api/surveys",
        json={
            "title": "Assessment Survey",
            "questions": [{"type": "Paragraph", "text": "Symptoms", "required": True, "options": []}],
            "sections": [],
        },
        headers=admin_headers,
    )
    survey_id = survey_res.json()["id"]
    public_token = survey_res.json()["public_token"]
    q_id = survey_res.json()["questions"][0]["id"]
    client.post(f"/api/surveys/{survey_id}/publish", headers=admin_headers)

    submit_res = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": q_id, "value": "Experiencing severe pain and difficulty walking."}]},
        headers=user_headers,
    )
    response_id = submit_res.json()["id"]

    # Assess response
    assess_res = client.post(f"/api/responses/{response_id}/assess", headers=admin_headers)
    assert assess_res.status_code == 200
    assessment = assess_res.json()
    assert "score" in assessment
    assert "severity" in assessment
    assert "current_status" in assessment
    assert "summary" in assessment
    assert "contributing_factors" in assessment
    assert "recommended_follow_up" in assessment
    assert "disclaimer" in assessment
