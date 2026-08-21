# Refactoring Changelog

## Summary of Changes

This changelog records all architectural and code quality refactoring performed on the existing Survey Builder codebase. Zero new business requirements or product features were introduced. All existing functionality, workflows, database schemas, and API contracts have been preserved with 100% backward compatibility.

---

## 1. Backend Refactoring

### Core & Cross-Cutting Foundation
- **Added `backend/app/core/config.py`**:
  - Implemented typed `Settings` with `pydantic-settings` (`DATABASE_URL`, `JWT_SECRET`, `JWT_ALGORITHM`, `CORS_ORIGINS`, `OPENAI_API_KEY`, `OPENAI_MODEL`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`).
  - Replaced hardcoded fallback credentials and secrets with configuration attributes.
- **Added `backend/app/core/database.py`**:
  - Encapsulated SQLAlchemy `engine`, `SessionLocal`, and `get_db` generator dependency.
- **Added `backend/app/core/security.py`**:
  - Encapsulated Argon2 password hashing (`pwdlib`), JWT token creation, and auth dependencies (`current_user`, `admin_user`, `bearer`).
- **Added `backend/app/core/middleware.py`**:
  - Implemented `CorrelationIdMiddleware` injecting `X-Request-ID` and `X-Correlation-ID` into request state and response headers.
- **Added `backend/app/core/logging.py`**:
  - Configured structured standard logger (`survey_builder`) with timestamp and log levels.
- **Added `backend/app/core/exceptions.py`**:
  - Created domain exception hierarchy (`AppException`, `NotFoundException`, `ConflictException`, `ValidationException`) and FastAPI global exception handlers with correlation ID reporting.

### Models Layer
- **Added `backend/app/models/base.py`**: DeclarativeBase definition.
- **Added `backend/app/models/user.py`**: `User` ORM model.
- **Added `backend/app/models/survey.py`**: `Survey`, `Question`, `LogicRule`, `SurveySection` ORM models.
- **Added `backend/app/models/assignment.py`**: `SurveyAssignment` ORM model.
- **Added `backend/app/models/response.py`**: `Response`, `ResponseAnswer` ORM models.
- **Added `backend/app/models/audit.py`**: `AuditLog` ORM model.
- **Added `backend/app/models/__init__.py`**: Re-exports all models and `Base` to maintain full Alembic migration compatibility.

### Domain Feature Modules (Router -> Service -> Repository)
- **Auth Module (`backend/app/modules/auth/`)**:
  - `schemas.py`: `RegisterRequest`, `LoginRequest`, `UserOut`, `TokenOut`.
  - `repository.py`: `UserRepository` (user lookup, creation, list respondents).
  - `service.py`: `AuthService` (business logic for registration, authentication, admin user creation).
  - `router.py`: FastAPI router mounted on `/api/auth`.
- **Surveys Module (`backend/app/modules/surveys/`)**:
  - `schemas.py`: `QuestionIn`, `QuestionOut`, `LogicRuleIn`, `LogicRuleOut`, `SectionIn`, `SectionOut`, `SurveyCreate`, `SurveyUpdate`, `SurveyOut`.
  - `repository.py`: `SurveyRepository` (survey CRUD, question cascades, logic rules, sections, audit logs).
  - `service.py`: `SurveyService` (lifecycle workflows: publish, unpublish, archive, validation, presentation mappers).
  - `router.py`: FastAPI router for `/api/surveys` and `/api/public/surveys/{token}`.
- **Assignments Module (`backend/app/modules/assignments/`)**:
  - `schemas.py`: `AssignmentRequest`, `AssignmentOut`, `AssignedSurveyOut`.
  - `repository.py`: `AssignmentRepository` (query assignments, filter by user/survey).
  - `service.py`: `AssignmentService` (assignment orchestration, validation).
  - `router.py`: FastAPI router for `/api/assignments` and `/api/me/assigned-surveys`.
- **Responses Module (`backend/app/modules/responses/`)**:
  - `schemas.py`: `ResponseAnswerIn`, `PublicResponseIn`, `ResponseAnswerOut`, `ResponseOut`.
  - `repository.py`: `ResponseRepository` (response creation, JSON answer serialization, query responses).
  - `service.py`: `ResponseService` (branching logic evaluator, required question checks, multiple-response constraint).
  - `router.py`: FastAPI router for response submission and review.
- **Analytics Module (`backend/app/modules/analytics/`)**:
  - `schemas.py`: `DashboardOut`, `AnalyticsOut`.
  - `service.py`: `AnalyticsService` (dashboard metrics aggregation, survey analytics rating calculation, CSV export stream).
  - `router.py`: FastAPI router for `/api/dashboard`, `/api/surveys/{id}/analytics`, `/api/surveys/{id}/responses/export`.
- **AI Module (`backend/app/modules/ai/`)**:
  - `schemas.py`: `GenerateRequest`, `GenerateResponse`, `LogicSuggestionRequest`, `LogicSuggestionResponse`, `ResponseAssessmentOut`.
  - `prompts.py`: Structured JSON schemas for OpenAI Responses API.
  - `provider.py`: Abstract `AIProvider` interface with `MockAIProvider` and `OpenAIProvider` implementations.
  - `service.py`: `AIService` managing provider execution and automatic mock fallback.
  - `router.py`: FastAPI router for `/api/ai/generate`, `/api/ai/suggest-logic`, `/api/ai/generate-survey`, `/api/responses/{id}/assess`.

### Main Application
- **Refactored `backend/app/main.py`**:
  - Decomposed 1,132-line monolithic file into clean app bootstrap registering middleware, lifespan, and domain routers.
  - Preserved backward-compatible re-exports for `Base`, models, schemas, and helper functions.

---

## 2. Frontend Refactoring

### API Client Layer
- **Added `frontend/src/api/client.js`**: Reusable Fetch wrapper with Bearer token injection and consistent error extraction.
- **Added domain API modules**: `authApi.js`, `surveysApi.js`, `assignmentsApi.js`, `responsesApi.js`, `analyticsApi.js`, `aiApi.js`.

### Constants & Utilities
- **Added `frontend/src/constants/questionTypes.js`**: Catalog of 16 question types.
- **Added `frontend/src/constants/templates.js`**: Survey template library.
- **Added `frontend/src/utils/session.js`**: Session token generation and sessionStorage helpers.
- **Added `frontend/src/utils/formatters.js`**: Date and JSX/text rendering helpers.

### Reusable UI Components
- **Added `frontend/src/components/common/`**: `Nav.jsx`, `Head.jsx`, `Footer.jsx`, `Toggle.jsx`, `AdminLoader.jsx`, `Stat.jsx`.
- **Added `frontend/src/components/tables/DataTable.jsx`**: AG Grid Community integration with quick search, pagination, and CSV/XLSX export.
- **Added `frontend/src/components/charts/`**: `ResponseChart.jsx` (interactive SVG), `StatusBreakdown.jsx` (CSS donut chart).
- **Added `frontend/src/components/modals/`**: `ActionMenu.jsx` (portal popover), `ResponseAssessment.jsx`.

### Feature Modules
- **Auth**: `frontend/src/features/auth/Login.jsx`.
- **Respondent Workspace**: `frontend/src/features/respondent/UserHome.jsx`.
- **Public Survey Runtime**: `frontend/src/features/public/PublicSurvey.jsx`, `PublicQuestionControl.jsx` (removed unreachable duplicate return code).
- **Survey Builder 5-Step Experience**:
  - `frontend/src/features/builder/AdminApp.jsx`
  - `frontend/src/features/builder/Step1Start.jsx`
  - `frontend/src/features/builder/Step2Suggestions.jsx`
  - `frontend/src/features/builder/Step3Design.jsx`
  - `frontend/src/features/builder/Step4Logic.jsx`
  - `frontend/src/features/builder/Step5Publish.jsx`
  - `frontend/src/features/builder/QuestionItem.jsx`
  - `frontend/src/features/builder/SurveyPreview.jsx`
- **Management Workspace**:
  - `frontend/src/features/management/ManagementPage.jsx`
  - `frontend/src/features/management/DashboardView.jsx`
  - `frontend/src/features/management/SurveysView.jsx`
  - `frontend/src/features/management/ResponsesView.jsx`
  - `frontend/src/features/management/AnalyticsView.jsx`
  - `frontend/src/features/management/TemplatesView.jsx`
  - `frontend/src/features/management/AssignmentsView.jsx`
  - `frontend/src/features/management/SettingsView.jsx`

### App Bootstrap
- **Added `frontend/src/App.jsx`**: Root router component managing route token matching and role-based view switching.
- **Refactored `frontend/src/main.jsx`**: Clean 10-line bootstrap rendering `<App />`.

---

## 3. Automated Test Suite

- **Added `backend/tests/conftest.py`**: Isolated in-memory SQLite fixtures and test clients with admin and user auth headers.
- **Added `backend/tests/test_auth.py`**: 6 tests for registration, login, JWT validation, `/api/auth/me`, and admin role checks.
- **Added `backend/tests/test_surveys.py`**: 4 tests for survey CRUD, question reordering/duplication, logic rules, publish validation, unpublish, archive, delete.
- **Added `backend/tests/test_assignments.py`**: 1 comprehensive test for assigning published surveys to respondents and listing assignments.
- **Added `backend/tests/test_responses.py`**: 2 tests for public survey retrieval, response submission, single/multiple response rule enforcement, and conditional branching logic evaluation.
- **Added `backend/tests/test_analytics.py`**: 1 test for dashboard metrics, survey analytics, ratings average, and CSV export.
- **Updated `backend/tests/test_ai.py`**: 5 tests for deterministic mock generation, logic suggestions, API endpoints, and response assessment.
- **Added `backend/tests/test_migrations.py`**: 2 tests verifying metadata schema integrity and data backward compatibility.
