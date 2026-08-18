# AI Survey Builder - Full Stack Working Copy

This repository contains an incremental React + FastAPI + PostgreSQL survey platform. The existing five-step builder is preserved and now connects to survey lifecycle, public response, dashboard, responses, analytics, and AI endpoints.

## Stack

- Frontend: React 19 + Vite + Lucide
- Backend: FastAPI + SQLAlchemy
- Database: PostgreSQL 17
- AI: OpenAI Responses API with deterministic local fallback
- Deployment: Docker Compose + Nginx

## What works

### Frontend
- 5-step survey creation experience
- AI prompt
- AI-generated question suggestions
- Add/remove/edit/duplicate questions
- Question type library
- Survey preview
- Survey settings
- Logic/branching screen
- Save/publish to backend
- Responsive UI

### Backend and public survey
- Health endpoint
- Create survey
- Read survey
- List surveys
- Update survey
- Delete survey
- AI generation endpoint
- PostgreSQL persistence
- Optional OpenAI integration with local/mock mode when no key is configured
- Secure public survey tokens, publish/unpublish/archive lifecycle
- Response submission, response listing, dashboard metrics, and analytics
- Sections and audit log persistence

## Start everything with Docker

1. Copy `.env.example` to `.env` (or configure `backend/.env` for direct local runs).
2. Optionally put your API key into the environment.
3. Run:

```bash
docker compose up --build
```

Open:

- Frontend: http://localhost:5173
- Backend Swagger: http://localhost:8000/docs
- Backend health: http://localhost:8000/api/health

Stop:

```bash
docker compose down
```

Remove the database volume too:

```bash
docker compose down -v
```

## Run without Docker

### Backend

```bash
cd backend
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install:

```bash
pip install -r requirements.txt
```

For local PostgreSQL, set:

```text
DATABASE_URL=postgresql+psycopg://survey:survey@localhost:5432/surveydb
```

Run migrations from the repository root:

```bash
alembic upgrade head
```

Then:

```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Vite proxies `/api` to `http://localhost:8000`.

## AI behavior

Without an OpenAI key, development remains usable. The backend returns deterministic local suggestions from:

```text
POST /api/ai/generate
```

With an OpenAI key, the same endpoint calls the OpenAI Responses API and requests structured JSON for the survey definition. The API is based on the current Responses API pattern documented by OpenAI.

## Database

PostgreSQL is used for persistence.

Tables:

- `surveys`
- `questions`
- `logic_rules`

The database is stored in the Docker volume:

```text
survey_pgdata
```

Schema changes are managed with Alembic, not `Base.metadata.create_all()`:

```bash
alembic upgrade head
alembic revision --autogenerate -m "describe change"
```

The public URL is returned as `http://localhost:5173/survey/{public_token}` after publishing. Database IDs are not used in that URL.

## Current production hardening status

The current slice does not yet include authentication/authorization, immutable survey versions, or a full template database. Those are the remaining production-hardening phases.

Before production, add:

- User/login and tenant isolation
- Survey ownership
- Role-based access
- Audit history/versioning
- Server-side validation
- API rate limiting
- CORS restriction
- Secrets management
- Question/logic reference validation
- Published survey immutable version
- Full response pagination/export and richer analytics
- AI usage/cost tracking
- Prompt/version management

## Implemented API surface

```text
/api/surveys/*
/api/surveys/{id}/publish
/api/surveys/{id}/unpublish
/api/surveys/{id}/archive
/api/surveys/{id}/responses
/api/surveys/{id}/analytics
/api/public/surveys/{token}
/api/public/surveys/{token}/responses
/api/dashboard
/api/ai/generate
/api/ai/suggest-logic

Swagger documentation is available at `http://localhost:8000/docs`.

## Authentication and roles

The application has two roles:

- `ADMIN`: access to the dashboard, survey builder, AI tools, responses, analytics, publishing, and settings.
- `USER`: can sign in and complete a published survey from its public token; administrative APIs return `403`.

Register a respondent account with `POST /api/auth/register` or the login screen. To bootstrap an administrator locally, set these variables before starting Uvicorn:

```powershell
$env:ADMIN_EMAIL="admin@example.com"
$env:ADMIN_PASSWORD="change-this-development-password"
uvicorn app.main:app --reload --port 8000
```

The admin is created on first startup if the account does not exist. With Docker, set `ADMIN_EMAIL` and `ADMIN_PASSWORD` in the root environment before `docker compose up --build`.
```
