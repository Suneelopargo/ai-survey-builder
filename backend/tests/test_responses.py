def test_public_survey_and_response_submission(client, admin_user_and_token, regular_user_and_token):
    admin_headers = admin_user_and_token["headers"]
    user_headers = regular_user_and_token["headers"]

    # 1. Create and publish survey
    survey_res = client.post(
        "/api/surveys",
        json={
            "title": "Public Feedback Survey",
            "description": "Please give your feedback",
            "questions": [
                {"type": "Rating", "text": "Overall score", "required": True, "options": []},
                {"type": "Paragraph", "text": "Additional comments", "required": False, "options": []},
            ],
            "sections": [],
        },
        headers=admin_headers,
    )
    survey_id = survey_res.json()["id"]
    public_token = survey_res.json()["public_token"]

    # Publish survey
    client.post(f"/api/surveys/{survey_id}/publish", headers=admin_headers)

    # 2. Fetch public survey
    pub_get_res = client.get(f"/api/public/surveys/{public_token}", headers=user_headers)
    assert pub_get_res.status_code == 200
    assert pub_get_res.json()["title"] == "Public Feedback Survey"
    q1_id = pub_get_res.json()["questions"][0]["id"]
    q2_id = pub_get_res.json()["questions"][1]["id"]

    # 3. Submit response missing required question -> 422
    invalid_submit = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": q2_id, "value": "Great!"}]},
        headers=user_headers,
    )
    assert invalid_submit.status_code == 422
    assert "is required" in invalid_submit.json()["detail"]

    # 4. Valid submit response
    valid_submit = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={
            "answers": [
                {"question_id": q1_id, "value": 5},
                {"question_id": q2_id, "value": "Great experience!"},
            ]
        },
        headers=user_headers,
    )
    assert valid_submit.status_code == 200
    response_data = valid_submit.json()
    assert response_data["status"] == "COMPLETED"
    assert len(response_data["answers"]) == 2

    # 5. Duplicate submission prevention (default allow_multiple_responses = False)
    dup_submit = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": q1_id, "value": 5}]},
        headers=user_headers,
    )
    assert dup_submit.status_code == 409

    # 6. Admin lists responses for survey
    admin_resp_res = client.get(f"/api/surveys/{survey_id}/responses", headers=admin_headers)
    assert admin_resp_res.status_code == 200
    assert len(admin_resp_res.json()) == 1

    # 7. User gets my responses
    my_resp_res = client.get("/api/me/responses", headers=user_headers)
    assert my_resp_res.status_code == 200
    assert len(my_resp_res.json()) == 1


def test_conditional_branching_logic_evaluation(client, admin_user_and_token, regular_user_and_token):
    admin_headers = admin_user_and_token["headers"]
    user_headers = regular_user_and_token["headers"]

    # Survey: Q1: "Do you have pets?" (Yes/No). If Yes -> Q2: "What pet?" (Required)
    create_res = client.post(
        "/api/surveys",
        json={
            "title": "Pet Survey",
            "questions": [
                {"type": "Yes / No", "text": "Do you have pets?", "required": True, "options": ["Yes", "No"]},
                {"type": "Short Text", "text": "What pet?", "required": True, "options": []},
            ],
            "sections": [],
        },
        headers=admin_headers,
    )
    survey = create_res.json()
    survey_id = survey["id"]
    q1_id = survey["questions"][0]["id"]
    q2_id = survey["questions"][1]["id"]

    # Add logic rule: If Q1 is "Yes" then show Q2
    update_res = client.put(
        f"/api/surveys/{survey_id}",
        json={
            "title": "Pet Survey",
            "status": "DRAFT",
            "anonymous_responses": True,
            "allow_multiple_responses": True,
            "questions": [
                {"type": "Yes / No", "text": "Do you have pets?", "required": True, "options": ["Yes", "No"]},
                {"type": "Short Text", "text": "What pet?", "required": True, "options": []},
            ],
            "logic_rules": [
                {"if_question_id": q1_id, "condition": "is", "value": "Yes", "then_question_id": q2_id}
            ],
            "sections": [],
        },
        headers=admin_headers,
    )
    assert update_res.status_code == 200
    public_token = update_res.json()["public_token"]
    updated_q1_id = update_res.json()["questions"][0]["id"]
    updated_q2_id = update_res.json()["questions"][1]["id"]

    client.post(f"/api/surveys/{survey_id}/publish", headers=admin_headers)

    # Case A: Answer "No". Q2 is hidden, so required check on Q2 should NOT fail even if Q2 is omitted
    res_no = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": updated_q1_id, "value": "No"}]},
        headers=user_headers,
    )
    assert res_no.status_code == 200

    # Case B: Answer "Yes". Q2 is visible and required. If Q2 is missing -> 422
    res_yes_missing = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": updated_q1_id, "value": "Yes"}]},
        headers=user_headers,
    )
    assert res_yes_missing.status_code == 422
    assert "is required" in res_yes_missing.json()["detail"]

    # Case C: Answer "Yes" and provide Q2 -> 200
    res_yes_valid = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={
            "answers": [
                {"question_id": updated_q1_id, "value": "Yes"},
                {"question_id": updated_q2_id, "value": "Dog"},
            ]
        },
        headers=user_headers,
    )
    assert res_yes_valid.status_code == 200
