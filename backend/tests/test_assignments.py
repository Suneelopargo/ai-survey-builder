def test_survey_assignments_workflow(client, admin_user_and_token, regular_user_and_token):
    admin_headers = admin_user_and_token["headers"]
    user_headers = regular_user_and_token["headers"]
    user_id = regular_user_and_token["id"]

    # 1. Create a survey (DRAFT)
    survey_res = client.post(
        "/api/surveys",
        json={
            "title": "Assigned Survey Test",
            "questions": [{"type": "Rating", "text": "Rate us", "required": True, "options": []}],
            "sections": [],
        },
        headers=admin_headers,
    )
    survey_id = survey_res.json()["id"]

    # Try assigning draft survey -> should fail (422)
    draft_assign_res = client.post(
        "/api/assignments",
        json={"user_id": user_id, "survey_id": survey_id},
        headers=admin_headers,
    )
    assert draft_assign_res.status_code == 422
    assert "Only published surveys can be assigned" in draft_assign_res.json()["detail"]

    # 2. Publish survey
    client.post(f"/api/surveys/{survey_id}/publish", headers=admin_headers)

    # 3. Assign published survey to user
    assign_res = client.post(
        "/api/assignments",
        json={"user_id": user_id, "survey_id": survey_id},
        headers=admin_headers,
    )
    assert assign_res.status_code == 200
    assignment_id = assign_res.json()["id"]
    assert assign_res.json()["user_email"] == regular_user_and_token["email"]

    # 4. List assignments as admin
    list_res = client.get("/api/assignments", headers=admin_headers)
    assert list_res.status_code == 200
    assert any(a["id"] == assignment_id for a in list_res.json())

    # 5. User checks assigned surveys
    user_assigned_res = client.get("/api/me/assigned-surveys", headers=user_headers)
    assert user_assigned_res.status_code == 200
    assigned_list = user_assigned_res.json()
    assert len(assigned_list) == 1
    assert assigned_list[0]["id"] == survey_id
    assert assigned_list[0]["completed"] is False

    # 6. Unassign
    unassign_res = client.delete(f"/api/assignments/{assignment_id}", headers=admin_headers)
    assert unassign_res.status_code == 200
    assert unassign_res.json() == {"deleted": True}
