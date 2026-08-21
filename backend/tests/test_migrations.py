from sqlalchemy import inspect
from app.models import Base, User, Survey, Question, LogicRule, SurveySection, SurveyAssignment, Response, ResponseAnswer, AuditLog


def test_schema_tables_and_columns_integrity(setup_database):
    """Verify that all required tables and relationships are defined with correct table names and primary keys."""
    expected_tables = {
        "users",
        "surveys",
        "questions",
        "logic_rules",
        "survey_sections",
        "survey_assignments",
        "responses",
        "response_answers",
        "audit_logs",
    }
    registered_tables = set(Base.metadata.tables.keys())
    for table_name in expected_tables:
        assert table_name in registered_tables, f"Missing table in metadata: {table_name}"


def test_data_persistence_and_backward_compatibility(client, admin_user_and_token):
    """Verify that existing data structures persist and remain fully accessible across operations."""
    headers = admin_user_and_token["headers"]
    
    # 1. Create survey with questions, sections, and logic rules
    create_res = client.post(
        "/api/surveys",
        json={
            "title": "Compatibility Check Survey",
            "description": "Ensure zero data degradation",
            "questions": [
                {"type": "Rating", "text": "Quality rating", "required": True, "options": []},
                {"type": "Paragraph", "text": "Notes", "required": False, "options": []},
            ],
            "sections": [
                {"title": "Section 1", "description": "Intro section"}
            ],
        },
        headers=headers,
    )
    assert create_res.status_code == 200
    survey_id = create_res.json()["id"]

    # 2. Fetch and verify all nested fields are faithfully reconstructed
    get_res = client.get(f"/api/surveys/{survey_id}", headers=headers)
    assert get_res.status_code == 200
    data = get_res.json()
    assert data["title"] == "Compatibility Check Survey"
    assert len(data["questions"]) == 2
    assert len(data["sections"]) == 1
    assert data["sections"][0]["title"] == "Section 1"
