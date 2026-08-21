# Current Code Quality & Architecture Assessment

## 1. Executive Summary

This assessment evaluates the current state of the Survey Builder application. The application is a functional, full-stack survey management system built with **FastAPI**, **React 19**, **PostgreSQL 17**, and **OpenAI**. 

While the system is functionally working and exhibits solid core features (5-step survey builder, AI generation/logic suggestion, respondent assignment, response collection, response assessment, and dashboard analytics), the entire codebase currently resides in two monolithic files:
- **Backend**: `backend/app/main.py` (1,132 lines containing configuration, ORM models, Pydantic schemas, security/auth, business logic, AI clients, database queries, and 17+ HTTP route handlers).
- **Frontend**: `frontend/src/main.jsx` (449 lines containing minified/dense multi-component definitions, API client, AG Grid integration, SVG charting, survey builder state machine, public survey form, and admin workspace).

This document details the architectural baseline, identified code smells, SOLID violations, technical debt, security findings, and testing landscape before any refactoring is initiated.

---

## 2. Current Architecture Overview

### 2.1 Backend Architecture
- **Framework**: FastAPI 0.116.1, Uvicorn 0.35.0, SQLAlchemy 2.0.43, Pydantic v2.
- **Organization**: Single-file monolith (`backend/app/main.py`).
- **Layers Present**: None. Routing, request parsing, authentication enforcement, database queries, transaction management, AI provider invocations, CSV streaming, and response serializations are handled inside the route functions.

### 2.2 Frontend Architecture
- **Framework**: React 19.1.1, Vite 7.1.0, Lucide React, AG Grid Community 36.1.0, XLSX 0.18.5.
- **Organization**: Single-file monolith (`frontend/src/main.jsx`) and a single CSS file (`frontend/src/styles.css`).
- **State Management**: Local React state (`useState`, `useEffect`) without separated domain stores, custom hooks, or feature modules.
- **Routing**: Lightweight URL path matching (`window.location.pathname.match(/^\/survey\/([^/]+)/)`) and role-based view switching.

### 2.3 Database Architecture
- **Engine**: PostgreSQL 17 (via `psycopg` 3.2.10).
- **Schema Management**: Alembic with 5 ordered revisions (`0001_initial_schema` to `0005_survey_assignments`).
- **Tables**: `users`, `surveys`, `questions`, `logic_rules`, `survey_sections`, `responses`, `response_answers`, `audit_logs`, `survey_assignments`.
- **Integrity**: Foreign keys with `CASCADE` and `SET NULL` ondelete actions, unique constraints on `public_token`, `users.email`, and `(user_id, survey_id)` for assignments.

### 2.4 AI Architecture
- **Provider**: OpenAI Responses API with structured JSON output schemas (`response_assessment`, `survey_definition`, `logic_suggestions`).
- **Fallback**: Deterministic local mock functions (`mock_generate`, `mock_suggest_logic`, `mock_assess_response`) when `OPENAI_API_KEY` is not set or when OpenAI API calls fail.
- **Coupling**: High coupling. Route handlers and helper functions directly instantiate `OpenAI(api_key=OPENAI_API_KEY)` and invoke the OpenAI SDK inline.

### 2.5 Security Architecture
- **Authentication**: JWT tokens (Bearer auth) signed with HMAC-SHA256, Argon2 password hashing via `pwdlib`.
- **Authorization**: Role-based access control (`ADMIN` vs `USER`).
- **Storage**: Tokens stored in browser `sessionStorage`.

---

## 3. Detailed Code Quality & Technical Debt Findings

### 3.1 SOLID Violations

| Principle | Violation Identified in Current Code |
| :--- | :--- |
| **Single Responsibility (SRP)** | `backend/app/main.py` is responsible for app config, DB connection, 8 ORM models, 25+ schemas, auth/JWT, DB queries, business workflows (logic evaluation, scoring, survey validation), AI execution, and HTTP routing. In frontend, `main.jsx` combines auth, management, builder state, preview, grid export, SVG rendering, and public survey execution in one file. |
| **Open / Closed (OCP)** | Adding a new question type or AI provider requires modifying hardcoded lists in validator schemas (`QuestionIn.validate_type`), preview switch statements, renderer switches (`PublicQuestionControl`), and AI generation prompt strings. |
| **Liskov Substitution (LSP)** | AI providers (Mock vs OpenAI) are not interchangeable polymorphic implementations; they are branches in `if not OPENAI_API_KEY` guards with different exception flows. |
| **Interface Segregation (ISP)** | API endpoints return fat or coupled data structures; frontend `DataTable` receives raw JSX tree children and parses child props dynamically rather than accepting typed row data. |
| **Dependency Inversion (DIP)** | Routers and domain functions directly depend on low-level details: `OpenAI` client SDK, `SessionLocal` SQLAlchemy sessions, and raw filesystem/environment variables rather than abstract interfaces or injected services. |

---

### 3.2 Code Smells & Architectural Issues

1. **Massive Monolithic Files**:
   - `backend/app/main.py` (1,132 lines).
   - `frontend/src/main.jsx` (449 minified/dense lines).
2. **Business Logic Buried in Route Handlers**:
   - `submit_public_response`: Iterative branching logic solver and required question validation is implemented directly inside the HTTP route handler.
   - `dashboard` and `survey_analytics`: Aggregation, rating computation, and date bucketing logic is directly written in route functions.
   - `export_responses`: CSV formatting and stream generation is inside the route handler.
3. **Dead / Unreachable Code**:
   - `frontend/src/main.jsx` lines 436-437 contains an unreachable duplicate return statement in `PublicSurvey`.
4. **Scattered JSON Serialization**:
   - Question `options_json` and ResponseAnswer `value` are stored as serialized JSON strings in SQL Text columns. Serialization and deserialization (`json.loads`, `json.dumps`) are manually repeated across 10+ places.
5. **Inconsistent Error Handling**:
   - Broad `except Exception:` catches without logging or context tracking in AI calls and logic suggestions.
   - Client errors returned as plain strings or generic JSON strings causing complex parsing logic on the frontend (`JSON.parse(e.message).detail`).
6. **Missing Request Tracing / Correlation IDs**:
   - No Request ID / Correlation ID header (`X-Request-ID` or `X-Correlation-ID`) across API requests, service calls, and logs.
7. **Inconsistent Logging**:
   - Backend relies on basic stdout from Uvicorn without structured JSON logs, log levels, or audit context.
8. **Hard-coded Fallbacks & Default Credentials**:
   - Default `DATABASE_URL` with hardcoded credentials in `main.py` (`postgresql+psycopg://postgres:New_password@127.0.0.1:5432/surveydb`).
   - Default `JWT_SECRET` (`development-only-change-me`).

---

## 4. Security Assessment

1. **Credential Safety**:
   - No committed live production API keys or passwords detected.
   - Hardcoded default connection strings and secrets exist as fallback defaults in development code; these must be externalized via `pydantic-settings` BaseSettings with strict validation in production mode.
2. **Authentication & Password Hashing**:
   - Uses Argon2 (`pwdlib[argon2]`) for password hashing.
   - JWT tokens use standard HS256 with user ID, email, and role claims.
3. **CORS Configuration**:
   - Configurable via `CORS_ORIGINS` environment variable, defaulting to `http://localhost:5173`.
4. **Input Validation**:
   - Pydantic v2 schemas validate input bounds on registration, question types, and responses.
5. **Error Information Leakage**:
   - Bare exceptions in some endpoints could leak internal details if unhandled; need centralized exception handling with safe client error responses and detailed internal logs with correlation IDs.

---

## 5. Testing & Verification Baseline

- **Current Tests**:
  - `backend/tests/test_ai.py` (2 unit tests for mock AI generation).
- **Test Gap**:
  - Missing tests for Authentication (register, login, me, token expiry).
  - Missing tests for Surveys CRUD (create, get, list, update, delete, publish, unpublish, archive).
  - Missing tests for Respondent assignments & access control.
  - Missing tests for Response submission with branching logic rules.
  - Missing tests for Dashboard and Analytics calculations.
  - Missing tests for CSV export.
  - Missing frontend unit/component tests.

---

## 6. Conclusion & Recommendation

The application's business features and contracts are well-defined and stable. The refactoring strategy should focus on:
1. Establishing comprehensive **characterization tests** to freeze existing behavior.
2. Restructuring the backend into a clean **Modular Monolith** (`app/core`, `app/modules/*`) with Repository, Service, Router, Schema, and Model layers.
3. Restructuring the frontend into clean **modular feature components, hooks, services, and types**.
4. Introducing **Structured Logging**, **Correlation IDs**, **Centralized Exception Handling**, and **Config Management**.
5. Introducing an **AI Provider Adapter Pattern** preserving deterministic fallback and structured OpenAI outputs.
6. Ensuring 100% backward compatibility for all API endpoints, database schemas, and frontend user workflows.
