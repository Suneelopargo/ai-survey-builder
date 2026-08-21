def test_create_get_list_survey(client, admin_user_and_token):
    headers = admin_user_and_token["headers"]
    
    # Create
    create_payload = {
        "title": "Customer Feedback 2026",
        "description": "Annual customer survey",
        "questions": [
            {
                "type": "Rating",
                "text": "How satisfied are you with our service?",
                "required": True,
                "options": [],
            },
            {
                "type": "Single Choice",
                "text": "How did you hear about us?",
                "required": False,
                "options": ["Search", "Friend", "Ad"],
            },
        ],
        "sections": [
            {
                "title": "General",
                "description": "General feedback questions",
            }
        ],
    }
    create_res = client.post("/api/surveys", json=create_payload, headers=headers)
    assert create_res.status_code == 200
    survey = create_res.json()
    survey_id = survey["id"]
    assert survey["title"] == "Customer Feedback 2026"
    assert survey["status"] == "DRAFT"
    assert len(survey["questions"]) == 2
    assert len(survey["sections"]) == 1
    assert survey["public_token"] is not None

    # Get by ID
    get_res = client.get(f"/api/surveys/{survey_id}", headers=headers)
    assert get_res.status_code == 200
    assert get_res.json()["id"] == survey_id

    # List
    list_res = client.get("/api/surveys", headers=headers)
    assert list_res.status_code == 200
    assert any(s["id"] == survey_id for s in list_res.json())


def test_update_survey_and_logic_rules(client, admin_user_and_token):
    headers = admin_user_and_token["headers"]

    # Create survey with questions
    create_res = client.post(
        "/api/surveys",
        json={
            "title": "Branching Survey",
            "description": "Test branching logic",
            "questions": [
                {"type": "Yes / No", "text": "Do you own a car?", "required": True, "options": ["Yes", "No"]},
                {"type": "Single Choice", "text": "What brand?", "required": True, "options": ["Tesla", "Toyota"]},
            ],
            "sections": [],
        },
        headers=headers,
    )
    survey = create_res.json()
    survey_id = survey["id"]
    q1_id = survey["questions"][0]["id"]
    q2_id = survey["questions"][1]["id"]

    # Update with logic rule
    update_payload = {
        "title": "Branching Survey Updated",
        "description": "Updated description",
        "status": "DRAFT",
        "anonymous_responses": True,
        "allow_multiple_responses": True,
        "show_progress_bar": True,
        "thank_you_message": "Thanks for taking our survey!",
        "questions": [
            {"type": "Yes / No", "text": "Do you own a car?", "required": True, "options": ["Yes", "No"]},
            {"type": "Single Choice", "text": "What brand?", "required": True, "options": ["Tesla", "Toyota"]},
        ],
        "logic_rules": [
            {
                "if_question_id": q1_id,
                "condition": "is",
                "value": "Yes",
                "then_question_id": q2_id,
            }
        ],
        "sections": [],
    }
    update_res = client.put(f"/api/surveys/{survey_id}", json=update_payload, headers=headers)
    assert update_res.status_code == 200
    updated = update_res.json()
    assert updated["title"] == "Branching Survey Updated"
    assert updated["allow_multiple_responses"] is True
    assert len(updated["logic_rules"]) == 1
    assert updated["logic_rules"][0]["value"] == "Yes"


def test_publish_unpublish_archive_lifecycle(client, admin_user_and_token):
    headers = admin_user_and_token["headers"]

    # Create empty survey -> publish should fail (must have at least one question)
    empty_res = client.post(
        "/api/surveys",
        json={"title": "Empty Survey", "description": "", "questions": [], "sections": []},
        headers=headers,
    )
    empty_id = empty_res.json()["id"]
    pub_empty_res = client.post(f"/api/surveys/{empty_id}/publish", headers=headers)
    assert pub_empty_res.status_code == 422
    assert "must have at least one question" in pub_empty_res.json()["detail"]

    # Create valid survey
    valid_res = client.post(
        "/api/surveys",
        json={
            "title": "Publishable Survey",
            "questions": [{"type": "Short Text", "text": "What is your name?", "required": False, "options": []}],
            "sections": [],
        },
        headers=headers,
    )
    survey_id = valid_res.json()["id"]

    # Publish
    pub_res = client.post(f"/api/surveys/{survey_id}/publish", headers=headers)
    assert pub_res.status_code == 200
    assert pub_res.json()["status"] == "PUBLISHED"

    # Unpublish
    unpub_res = client.post(f"/api/surveys/{survey_id}/unpublish", headers=headers)
    assert unpub_res.status_code == 200
    assert unpub_res.json()["status"] == "DRAFT"

    # Archive
    arch_res = client.post(f"/api/surveys/{survey_id}/archive", headers=headers)
    assert arch_res.status_code == 200
    assert arch_res.json()["status"] == "ARCHIVED"


def test_delete_survey(client, admin_user_and_token):
    headers = admin_user_and_token["headers"]
    create_res = client.post(
        "/api/surveys",
        json={"title": "To Delete", "questions": [], "sections": []},
        headers=headers,
    )
    survey_id = create_res.json()["id"]

    del_res = client.delete(f"/api/surveys/{survey_id}", headers=headers)
    assert del_res.status_code == 200
    assert del_res.json() == {"deleted": True}

    get_res = client.get(f"/api/surveys/{survey_id}", headers=headers)
    assert get_res.status_code == 404
