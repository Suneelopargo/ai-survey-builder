def test_dashboard_and_survey_analytics(client, admin_user_and_token, regular_user_and_token):
    admin_headers = admin_user_and_token["headers"]
    user_headers = regular_user_and_token["headers"]

    # 1. Create survey
    create_res = client.post(
        "/api/surveys",
        json={
            "title": "Analytics Survey",
            "questions": [
                {"type": "Rating", "text": "Score", "required": True, "options": []},
            ],
            "sections": [],
        },
        headers=admin_headers,
    )
    survey_id = create_res.json()["id"]
    q_id = create_res.json()["questions"][0]["id"]

    # Update with allow_multiple_responses = True
    update_res = client.put(
        f"/api/surveys/{survey_id}",
        json={
            "title": "Analytics Survey",
            "allow_multiple_responses": True,
            "questions": [
                {"type": "Rating", "text": "Score", "required": True, "options": []},
            ],
            "logic_rules": [],
            "sections": [],
        },
        headers=admin_headers,
    )
    public_token = update_res.json()["public_token"]
    updated_q_id = update_res.json()["questions"][0]["id"]

    client.post(f"/api/surveys/{survey_id}/publish", headers=admin_headers)

    # 2. Submit responses with ratings 8 and 10
    res1 = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": updated_q_id, "value": 8}]},
        headers=user_headers,
    )
    assert res1.status_code == 200

    res2 = client.post(
        f"/api/public/surveys/{public_token}/responses",
        json={"answers": [{"question_id": updated_q_id, "value": 10}]},
        headers=user_headers,
    )
    assert res2.status_code == 200

    # 3. Test Dashboard endpoint
    dash_res = client.get("/api/dashboard", headers=admin_headers)
    assert dash_res.status_code == 200
    dash_data = dash_res.json()
    assert dash_data["total_surveys"] >= 1
    assert dash_data["published_surveys"] >= 1
    assert dash_data["total_responses"] >= 2
    assert dash_data["completion_rate"] == 100.0
    assert len(dash_data["recent_surveys"]) >= 1

    # 4. Test Survey Analytics endpoint
    analytics_res = client.get(f"/api/surveys/{survey_id}/analytics", headers=admin_headers)
    assert analytics_res.status_code == 200
    analytics_data = analytics_res.json()
    assert analytics_data["total_responses"] == 2
    assert analytics_data["completed_responses"] == 2
    assert analytics_data["average_rating"] == 9.0  # (8 + 10) / 2
    assert len(analytics_data["responses_by_day"]) >= 1

    # 5. Test CSV Export endpoint
    csv_res = client.get(f"/api/surveys/{survey_id}/responses/export", headers=admin_headers)
    assert csv_res.status_code == 200
    assert csv_res.headers["content-type"].startswith("text/csv")
    csv_text = csv_res.text
    assert "Response ID,Date,Status,Score" in csv_text
    assert "10" in csv_text or "8" in csv_text
