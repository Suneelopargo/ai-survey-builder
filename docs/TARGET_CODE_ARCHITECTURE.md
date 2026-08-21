# Target Code Architecture & Design Specification

## 1. Architectural Vision: Pragmatic Modular Monolith

The refactored architecture establishes a clean, scalable, testable, and maintainable foundation while retaining the existing technology stack, database schemas, and API contracts.

```
ai-survey-builder/
├── alembic/                       # Database migrations (maintained & untouched)
├── backend/
│   ├── app/
│   │   ├── core/                  # Cross-cutting foundational concerns
│   │   │   ├── config.py          # Typed application settings via Pydantic
│   │   │   ├── database.py        # Engine, sessionmaker, get_db dependency
│   │   │   ├── security.py        # Password hashing & JWT utilities
│   │   │   ├── middleware.py      # Request ID / Correlation ID tracking
│   │   │   ├── logging.py         # Structured logging configuration
│   │   │   └── exceptions.py      # Unified error hierarchy & exception handlers
│   │   │
│   │   ├── models/                # SQLAlchemy Declarative Models (Base & entity definitions)
│   │   │   ├── __init__.py        # Re-exports all models & Base for Alembic compatibility
│   │   │   ├── base.py            # Declarative Base
│   │   │   ├── user.py            # User model
│   │   │   ├── survey.py          # Survey, Question, LogicRule, SurveySection models
│   │   │   ├── response.py        # Response, ResponseAnswer models
│   │   │   ├── assignment.py      # SurveyAssignment model
│   │   │   └── audit.py           # AuditLog model
│   │   │
│   │   ├── modules/               # Domain Feature Modules
│   │   │   ├── auth/              # Authentication & User Management
│   │   │   │   ├── router.py
│   │   │   │   ├── schemas.py
│   │   │   │   ├── service.py
│   │   │   │   └── repository.py
│   │   │   ├── surveys/           # Survey Authoring & Management
│   │   │   │   ├── router.py
│   │   │   │   ├── schemas.py
│   │   │   │   ├── service.py
│   │   │   │   └── repository.py
│   │   │   ├── assignments/       # Survey Assignments to Respondents
│   │   │   │   ├── router.py
│   │   │   │   ├── schemas.py
│   │   │   │   ├── service.py
│   │   │   │   └── repository.py
│   │   │   ├── responses/         # Public & Admin Responses Submission & Retrieval
│   │   │   │   ├── router.py
│   │   │   │   ├── schemas.py
│   │   │   │   ├── service.py
│   │   │   │   └── repository.py
│   │   │   ├── analytics/         # Dashboard & Survey Analytics & CSV Export
│   │   │   │   ├── router.py
│   │   │   │   ├── schemas.py
│   │   │   │   └── service.py
│   │   │   └── ai/                # AI Survey Generation, Logic Suggestion, & Assessment
│   │   │       ├── router.py
│   │   │       ├── schemas.py
│   │   │       ├── service.py
│   │   │       ├── provider.py    # AIProvider interface & adapters (OpenAI & Mock)
│   │   │       └── prompts.py     # Prompt templates & schemas
│   │   │
│   │   └── main.py                # App factory, router registration, lifespan & CORS
│   │
│   └── tests/                     # Test Suite
│       ├── conftest.py            # In-memory test fixtures & API test client
│       ├── test_auth.py           # Auth & access control tests
│       ├── test_surveys.py        # Survey CRUD & lifecycle tests
│       ├── test_assignments.py    # Survey assignment tests
│       ├── test_responses.py      # Response submission & logic evaluation tests
│       ├── test_analytics.py      # Dashboard, analytics, & CSV export tests
│       ├── test_ai.py             # AI generation & provider fallback tests
│       └── test_migrations.py     # Schema integrity & data backward compatibility tests
│
└── frontend/
    └── src/
        ├── api/                   # Centralized API client & endpoint functions
        │   ├── client.js          # Fetch wrapper with Bearer token & error normalization
        │   ├── authApi.js
        │   ├── surveysApi.js
        │   ├── assignmentsApi.js
        │   ├── responsesApi.js
        │   ├── analyticsApi.js
        │   └── aiApi.js
        │
        ├── constants/             # Constants & Templates
        │   ├── questionTypes.js   # Question type catalog
        │   └── templates.js       # Predefined template library
        │
        ├── utils/                 # Pure helper functions
        │   ├── session.js         # Token generation & storage helpers
        │   └── formatters.js      # Date & text formatters
        │
        ├── components/            # Reusable UI & Layout Components
        │   ├── common/            # Nav, Head, Footer, Toggle, AdminLoader, Stat
        │   ├── tables/            # DataTable (AG Grid wrapper with Search, Export, Pagination)
        │   ├── charts/            # ResponseChart (SVG) & StatusBreakdown (CSS donut)
        │   └── modals/            # ActionMenu, ResponseAssessment
        │
        ├── features/              # Feature-specific Views & Logic
        │   ├── auth/              # Login & Registration components
        │   ├── respondent/        # Respondent Home & My Responses
        │   ├── public/            # Public Survey runtime & dynamic controls
        │   ├── builder/           # 5-step Survey Builder
        │   │   ├── AdminApp.jsx
        │   │   ├── Step1Start.jsx
        │   │   ├── Step2Suggestions.jsx
        │   │   ├── Step3Design.jsx
        │   │   ├── Step4Logic.jsx
        │   │   ├── Step5Publish.jsx
        │   │   ├── QuestionItem.jsx
        │   │   └── SurveyPreview.jsx
        │   └── management/        # Admin Management Pages
        │       ├── ManagementPage.jsx
        │       ├── DashboardView.jsx
        │       ├── SurveysView.jsx
        │       ├── ResponsesView.jsx
        │       ├── AnalyticsView.jsx
        │       ├── TemplatesView.jsx
        │       ├── AssignmentsView.jsx
        │       └── SettingsView.jsx
        │
        ├── App.jsx                # Root router & role dispatch
        ├── main.jsx               # React DOM bootstrap
        └── styles.css             # Unified application stylesheet
```

---

## 2. Canonical Survey Definition & Data Contract

To ensure seamless extensibility for future capabilities (such as versioning or participant management in future phases) without altering current database structures, the canonical Survey Definition contract is formalized as follows:

```json
{
  "id": 1,
  "title": "Customer Satisfaction Survey",
  "description": "Tell us about your recent experience.",
  "status": "PUBLISHED",
  "anonymous_responses": true,
  "allow_multiple_responses": false,
  "show_progress_bar": true,
  "thank_you_message": "Thank you for your valuable feedback!",
  "public_token": "aB3_...",
  "created_at": "2026-08-21T07:56:00Z",
  "updated_at": "2026-08-21T07:56:00Z",
  "questions": [
    {
      "id": 101,
      "position": 0,
      "type": "Single Choice",
      "text": "How did you hear about us?",
      "required": true,
      "options": ["Search", "Friend", "Advertisement"]
    }
  ],
  "logic_rules": [
    {
      "id": 201,
      "if_question_id": 101,
      "condition": "is",
      "value": "Search",
      "then_question_id": 102
    }
  ],
  "sections": [
    {
      "id": 301,
      "position": 0,
      "title": "Demographics",
      "description": "Basic background information"
    }
  ]
}
```

### Supported Question Types Catalog
- `Single Choice`
- `Multiple Choice`
- `Rating`
- `Yes / No`
- `Dropdown`
- `Short Text`
- `Paragraph`
- `Number`
- `Date`
- `Date Time`
- `Email`
- `Phone`
- `File Upload`
- `Net Promoter Score`
- `Matrix / Likert`
- `Section / Page`

---

## 3. Backend Design Principles & Layering

### 3.1 Layer Separation
```
HTTP Request
    ↓
API Router (FastAPI) [Request validation, auth dependencies, status codes]
    ↓
Service Layer [Business workflows, rule engine, scoring logic, aggregation]
    ↓
Repository Layer [Encapsulated SQLAlchemy queries and transactional commits/flushes]
    ↓
Database (PostgreSQL)
```

### 3.2 Dependency Inversion for AI
The AI module decouples application workflows from external vendor SDKs using an abstract `AIProvider` interface:
- `MockAIProvider`: Pure deterministic fallback when API key is unset or external calls fail.
- `OpenAIProvider`: Implements `AIProvider` using the official OpenAI Responses API.
- `AIService`: Interacts solely with `AIProvider` and manages fallback recovery cleanly with structured logs.

### 3.3 Cross-Cutting Architecture
- **Request Tracing**: `CorrelationIdMiddleware` assigns or propagates `X-Request-ID` and `X-Correlation-ID` across every incoming request and attaches it to request state and response headers.
- **Unified Error Handling**: Custom exception hierarchy mapped to standard JSON response envelopes without leaking database internals or stack traces.
- **Config Management**: Pydantic `BaseSettings` reading environment variables with secure defaults and type casting.

---

## 4. Frontend Design Principles & Modularity

### 4.1 Separation of Concerns
- **API Client Layer**: Pure asynchronous functions that handle authentication headers, endpoint paths, and unified error parsing.
- **Feature Modules**: Organized by domain (`auth`, `builder`, `management`, `public`, `respondent`) with modular sub-components.
- **Clean Component Hierarchy**:
  - Reusable presentation components for tables, charts, and interactive controls.
  - State management scoped cleanly per feature view.
  - Zero dead or unreachable code blocks.

---

## 5. Stability & Non-Breaking Invariants

1. **API Endpoints**: 100% of existing route paths, HTTP methods, status codes, query parameters, and JSON payloads remain identical.
2. **Database Schemas**: Zero table changes, zero column alterations, and no destructive migrations.
3. **User Experience**: Identical visual appearance, CSS styling, step workflow, and user interactions.
