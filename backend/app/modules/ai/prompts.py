SURVEY_GENERATION_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "description": {"type": "string"},
        "questions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "type": {"type": "string"},
                    "text": {"type": "string"},
                    "required": {"type": "boolean"},
                    "options": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["type", "text", "required", "options"],
                "additionalProperties": False,
            },
        },
    },
    "required": ["title", "description", "questions"],
    "additionalProperties": False,
}

LOGIC_SUGGESTION_SCHEMA = {
    "type": "object",
    "properties": {
        "rules": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "if_question_index": {"type": "integer", "minimum": 0},
                    "condition": {"type": "string", "enum": ["is", "is not"]},
                    "value": {"type": "string"},
                    "then_question_index": {"type": "integer", "minimum": 0},
                },
                "required": ["if_question_index", "condition", "value", "then_question_index"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["rules"],
    "additionalProperties": False,
}

RESPONSE_ASSESSMENT_SCHEMA = {
    "type": "object",
    "properties": {
        "score": {"type": "integer", "minimum": 0, "maximum": 100},
        "severity": {"type": "string", "enum": ["Low", "Moderate", "High"]},
        "current_status": {"type": "string"},
        "summary": {"type": "string"},
        "contributing_factors": {"type": "array", "items": {"type": "string"}},
        "recommended_follow_up": {"type": "array", "items": {"type": "string"}},
        "disclaimer": {"type": "string"},
    },
    "required": [
        "score",
        "severity",
        "current_status",
        "summary",
        "contributing_factors",
        "recommended_follow_up",
        "disclaimer",
    ],
    "additionalProperties": False,
}
