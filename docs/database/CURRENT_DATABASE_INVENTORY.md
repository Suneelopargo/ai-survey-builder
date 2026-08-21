# Current Database Inventory & Assessment

## 1. Executive Summary

This inventory analyzes the existing PostgreSQL database schema (`latestdb08212026.sql`), active SQLAlchemy models (`backend/app/models/`), and Alembic migrations (revisions `0001` through `0005`). 

The current database represents the standalone **Survey Builder** domain. It stores survey templates, questions, response answers, user authentication credentials, respondent assignments, and basic audit actions.

---

## 2. Table-by-Table Inventory

### 2.1 Table: `users`
- **Purpose**: Stores system user accounts for authentication and role-based access.
- **Primary Key**: `id` (`integer`, auto-increment sequence `users_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `email` (VARCHAR(255), UNIQUE, NOT NULL, indexed)
  - `password_hash` (VARCHAR(255), NOT NULL)
  - `role` (VARCHAR(30), NOT NULL, default `'USER'`, indexed)
  - `is_active` (BOOLEAN, NOT NULL, default `true`)
  - `created_at` (TIMESTAMP WITH TIME ZONE, default `now()`)
- **Foreign Keys**: None.
- **Unique Constraints**: `users_email_key` (`email`).
- **Indexes**:
  - `users_pkey` (PRIMARY KEY on `id`)
  - `ix_users_email` (UNIQUE on `email`)
  - `ix_users_role` (INDEX on `role`)
- **Referenced By**:
  - `survey_assignments.user_id` (FK `CASCADE`)
  - `responses.user_id` (FK `SET NULL`)
- **Application Usage**: Auth routes (`/api/auth/register`, `/api/auth/login`, `/api/auth/me`), admin bootstrap, role check.
- **Current Problems / Limitations**:
  - Only stores credentials and role string.
  - Does not distinguish system staff from research participants.
  - Lacks profile fields (first name, last name, phone, title) and site/study scoping.
- **EnrollNow Reuse Decision**: **EXTEND**
  - Keep `users` strictly for **System Users / Staff / Admins**.
  - Separate study subjects/patients into a distinct `participants` table.
  - Add optional first/last name, phone, and organization/site relationships.

---

### 2.2 Table: `surveys`
- **Purpose**: Stores survey definitions, metadata, lifecycle status, and display configuration.
- **Primary Key**: `id` (`integer`, auto-increment sequence `surveys_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `title` (VARCHAR(255), NOT NULL)
  - `description` (TEXT, NOT NULL, default `''`)
  - `status` (VARCHAR(30), NOT NULL, default `'DRAFT'`)
  - `anonymous_responses` (BOOLEAN, NOT NULL, default `true`)
  - `allow_multiple_responses` (BOOLEAN, NOT NULL, default `false`)
  - `show_progress_bar` (BOOLEAN, NOT NULL, default `true`)
  - `thank_you_message` (TEXT, NOT NULL, default `'Thank you for your valuable feedback!'`)
  - `public_token` (VARCHAR(64), UNIQUE, NOT NULL, indexed)
  - `created_at` (TIMESTAMP WITH TIME ZONE, default `now()`)
  - `updated_at` (TIMESTAMP WITH TIME ZONE, default `now()`)
- **Foreign Keys**: None.
- **Unique Constraints**: `surveys_public_token_key` (`public_token`).
- **Indexes**:
  - `surveys_pkey` (PRIMARY KEY on `id`)
  - `ix_surveys_public_token` (UNIQUE on `public_token`)
- **Referenced By**:
  - `questions.survey_id` (FK `CASCADE`)
  - `logic_rules.survey_id` (FK `CASCADE`)
  - `survey_sections.survey_id` (FK `CASCADE`)
  - `responses.survey_id` (FK `CASCADE`)
  - `survey_assignments.survey_id` (FK `CASCADE`)
  - `audit_logs.survey_id` (FK `CASCADE`)
- **Application Usage**: Survey CRUD, publishing lifecycle, dashboard metrics, public survey lookup.
- **Current Problems / Limitations**:
  - Surveys are global and not scoped to an EnrollNow `study_id`.
  - Lacks EnrollNow settings: `is_global`, `trigger_email_notification`, `enable_econsent_countersign`, `require_recaptcha`.
  - Updating a published survey mutates questions in-place rather than preserving immutable versions.
- **EnrollNow Reuse Decision**: **EXTEND**
  - Add `study_id` (FK to `studies`, nullable for legacy standalone surveys).
  - Add EnrollNow feature toggles (`is_global_submission`, `trigger_email_notification`, `enable_econsent_countersign`, `require_recaptcha`).
  - Introduce `survey_versions` for immutable historical snapshots.

---

### 2.3 Table: `questions`
- **Purpose**: Stores individual survey questions, display positions, types, and options.
- **Primary Key**: `id` (`integer`, auto-increment sequence `questions_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `survey_id` (INTEGER, FK `surveys.id`, NOT NULL)
  - `position` (INTEGER, NOT NULL, default `0`)
  - `type` (VARCHAR(50), NOT NULL)
  - `text` (TEXT, NOT NULL)
  - `required` (BOOLEAN, NOT NULL, default `false`)
  - `options_json` (TEXT, NOT NULL, default `'[]'`)
- **Foreign Keys**: `survey_id` -> `surveys.id` (`ON DELETE CASCADE`).
- **Unique Constraints**: None.
- **Indexes**:
  - `questions_pkey` (PRIMARY KEY on `id`)
- **Referenced By**:
  - `response_answers.question_id` (FK `CASCADE`)
- **Application Usage**: Question authoring, rendering in builder and public forms.
- **Current Problems / Limitations**:
  - `options_json` stores choices as serialized JSON text; lacks normalization for rich options.
  - Does not link question to EnrollNow participant profile custom variables (`custom_variable_id`).
  - Question positions are overwritten during whole-survey updates.
- **EnrollNow Reuse Decision**: **EXTEND & NORMALIZE**
  - Add optional `custom_variable_id` (FK to `study_custom_variables`).
  - Support `question_options` child table for relational choices while retaining backward-compatible options representation.

---

### 2.4 Table: `logic_rules`
- **Purpose**: Stores conditional branching rules between survey questions.
- **Primary Key**: `id` (`integer`, auto-increment sequence `logic_rules_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `survey_id` (INTEGER, FK `surveys.id`, NOT NULL)
  - `if_question_id` (INTEGER, NOT NULL)
  - `condition` (VARCHAR(30), NOT NULL)
  - `value` (VARCHAR(255), NOT NULL)
  - `then_question_id` (INTEGER, NOT NULL)
- **Foreign Keys**: `survey_id` -> `surveys.id` (`ON DELETE CASCADE`).
- **Unique Constraints**: None.
- **Indexes**: `logic_rules_pkey` (PRIMARY KEY on `id`).
- **Application Usage**: Evaluates question visibility during response submission.
- **Current Problems / Limitations**:
  - Only supports `show_question` action (`then_question_id`).
  - Cannot set EnrollNow participant status (`Screen Pass` / `Screen Fail`).
  - `if_question_id` and `then_question_id` are plain integers without explicit FK constraints.
- **EnrollNow Reuse Decision**: **EXTEND**
  - Add explicit foreign keys on question references.
  - Add `then_action` (`SHOW_QUESTION`, `SET_STATUS`) and `then_status_id` (FK to `participant_statuses`).

---

### 2.5 Table: `survey_sections`
- **Purpose**: Groups questions into multi-page or titled sections.
- **Primary Key**: `id` (`integer`, auto-increment sequence `survey_sections_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `survey_id` (INTEGER, FK `surveys.id`, NOT NULL)
  - `title` (VARCHAR(255), NOT NULL)
  - `description` (TEXT, NOT NULL, default `''`)
  - `position` (INTEGER, NOT NULL, default `0`)
- **Foreign Keys**: `survey_id` -> `surveys.id` (`ON DELETE CASCADE`).
- **Indexes**:
  - `survey_sections_pkey` (PRIMARY KEY on `id`)
  - `ix_survey_sections_survey_id` (INDEX on `survey_id`)
- **Application Usage**: Section demarcation in survey builder.
- **EnrollNow Reuse Decision**: **KEEP**
  - Retain for survey pagination and multi-page intake forms.

---

### 2.6 Table: `responses`
- **Purpose**: Represents a completed or submitted survey response session.
- **Primary Key**: `id` (`integer`, auto-increment sequence `responses_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `survey_id` (INTEGER, FK `surveys.id`, NOT NULL)
  - `user_id` (INTEGER, FK `users.id`, nullable)
  - `status` (VARCHAR(30), NOT NULL, default `'COMPLETED'`)
  - `session_token` (VARCHAR(128), nullable)
  - `started_at` (TIMESTAMP WITH TIME ZONE, default `now()`)
  - `completed_at` (TIMESTAMP WITH TIME ZONE, nullable)
- **Foreign Keys**:
  - `survey_id` -> `surveys.id` (`ON DELETE CASCADE`)
  - `user_id` -> `users.id` (`ON DELETE SET NULL`)
- **Indexes**:
  - `responses_pkey` (PRIMARY KEY on `id`)
  - `ix_responses_survey_id` (INDEX on `survey_id`)
  - `ix_responses_user_id` (INDEX on `user_id`)
  - `ix_responses_status` (INDEX on `status`)
  - `ix_responses_session_token` (INDEX on `session_token`)
- **Application Usage**: Response collection, submission prevention, dashboard metrics, CSV export.
- **Current Problems / Limitations**:
  - Lacks reference to `participant_id`, `study_id`, and `survey_version_id`.
  - Lacks `submission_type` (`INTERNAL` [staff screening] vs `EXTERNAL` [public volunteer]).
- **EnrollNow Reuse Decision**: **EXTEND**
  - Add `study_id` (FK to `studies`), `participant_id` (FK to `participants`), `participant_study_id` (FK to enrollment), `survey_version_id` (FK to versions), and `submission_type`.

---

### 2.7 Table: `response_answers`
- **Purpose**: Stores answers to specific questions within a survey response.
- **Primary Key**: `id` (`integer`, auto-increment sequence `response_answers_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `response_id` (INTEGER, FK `responses.id`, NOT NULL)
  - `question_id` (INTEGER, FK `questions.id`, NOT NULL)
  - `value` (TEXT, NOT NULL, default `''`)
- **Foreign Keys**:
  - `response_id` -> `responses.id` (`ON DELETE CASCADE`)
  - `question_id` -> `questions.id` (`ON DELETE CASCADE`)
- **Indexes**:
  - `response_answers_pkey` (PRIMARY KEY on `id`)
  - `ix_response_answers_response_id` (INDEX on `response_id`)
  - `ix_response_answers_question_id` (INDEX on `question_id`)
- **Application Usage**: Storing question values as JSON strings.
- **EnrollNow Reuse Decision**: **EXTEND**
  - Keep normalized structure; add optional `custom_variable_id` to trace answers that write to participant variables.

---

### 2.8 Table: `survey_assignments`
- **Purpose**: Records administrative assignment of published surveys to registered respondents.
- **Primary Key**: `id` (`integer`, auto-increment sequence `survey_assignments_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `user_id` (INTEGER, FK `users.id`, NOT NULL)
  - `survey_id` (INTEGER, FK `surveys.id`, NOT NULL)
  - `assigned_at` (TIMESTAMP WITH TIME ZONE, default `now()`)
- **Foreign Keys**:
  - `user_id` -> `users.id` (`ON DELETE CASCADE`)
  - `survey_id` -> `surveys.id` (`ON DELETE CASCADE`)
- **Unique Constraints**: `uq_survey_assignments_user_survey` (`user_id`, `survey_id`).
- **Indexes**:
  - `survey_assignments_pkey` (PRIMARY KEY on `id`)
  - `ix_survey_assignments_user_id` (INDEX on `user_id`)
  - `ix_survey_assignments_survey_id` (INDEX on `survey_id`)
- **Application Usage**: `/api/assignments`, `/api/me/assigned-surveys`.
- **EnrollNow Reuse Decision**: **KEEP / COMPATIBILITY**
  - Retain for direct user assignment workflows.

---

### 2.9 Table: `audit_logs`
- **Purpose**: Records survey lifecycle events (created, published, updated, archived).
- **Primary Key**: `id` (`integer`, auto-increment sequence `audit_logs_id_seq`).
- **Columns**:
  - `id` (INTEGER, PK, NOT NULL)
  - `survey_id` (INTEGER, FK `surveys.id`, NOT NULL)
  - `action` (VARCHAR(50), NOT NULL)
  - `created_at` (TIMESTAMP WITH TIME ZONE, default `now()`)
- **Foreign Keys**: `survey_id` -> `surveys.id` (`ON DELETE CASCADE`).
- **Indexes**:
  - `audit_logs_pkey` (PRIMARY KEY on `id`)
  - `ix_audit_logs_survey_id` (INDEX on `survey_id`)
- **Application Usage**: Audit trailing on survey lifecycle transitions.
- **Current Problems / Limitations**:
  - Tied strictly to `survey_id`. Does not track user ID (`actor_user_id`), entity types, IP addresses, correlation IDs, or change diffs.
- **EnrollNow Reuse Decision**: **EXTEND & GENERALIZE**
  - Generalize into enterprise audit log supporting `actor_user_id`, `study_id`, `entity_type`, `entity_id`, `action`, `correlation_id`, `details_json`.

---

### 2.10 Table: `alembic_version`
- **Purpose**: Tracks executed Alembic migration revisions.
- **Primary Key**: `version_num` (`varchar(32)`).
- **EnrollNow Reuse Decision**: **KEEP**

---

## 3. Classification Summary Matrix

| Table Name | Current Rows in SQL Dump | Classification | Primary Justification |
| :--- | :---: | :--- | :--- |
| `users` | 5 | **EXTEND** | Retain for staff/admin auth; separate clinical subjects into `participants`. |
| `surveys` | 3 | **EXTEND** | Add `study_id` scoping and EnrollNow survey settings (eConsent, reCAPTCHA, etc.). |
| `questions` | 17 | **EXTEND** | Add `custom_variable_id` linkage and normalize options structure. |
| `logic_rules` | 7 | **EXTEND** | Add FK constraints and status-setting action (`then_status_id` for Screen Pass/Fail). |
| `survey_sections` | 0 | **KEEP** | Standard structure for multi-page surveys. |
| `responses` | 3 | **EXTEND** | Link to `study_id`, `participant_id`, `survey_version_id`, and `submission_type`. |
| `response_answers` | 11 | **EXTEND** | Retain normalized answer storage; add `custom_variable_id` traceability. |
| `survey_assignments`| 2 | **KEEP** | Preserve user survey assignment contract. |
| `audit_logs` | 8 | **EXTEND** | Generalize to full enterprise audit log with actor and correlation tracking. |
| `alembic_version` | 1 | **KEEP** | Alembic schema migration management. |
