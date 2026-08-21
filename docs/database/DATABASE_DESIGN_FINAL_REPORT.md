# EnrollNow Complete Database Architecture, Normalized Data Model & Migration Blueprint — Final Report

## 1. Current Database Summary
The baseline database schema (`latestdb08212026.sql` / Alembic revision `0005_survey_assignments`) represents a standalone **Survey Builder** application. It contains 10 tables managing survey authoring, question options, response answers, user authentication, survey assignments, and basic survey lifecycle audit logs.

---

## 2. Current Table Inventory
1. `alembic_version`: Migration revision tracking table (`version_num = '0005_survey_assignments'`).
2. `users`: System user credentials, email, password hash (Argon2), role (`ADMIN` / `USER`), active status.
3. `surveys`: Survey templates, title, description, status (`DRAFT`, `PUBLISHED`, `ARCHIVED`), toggles, public token.
4. `questions`: Survey questions, position, type, text, required flag, options stored as serialized JSON text.
5. `logic_rules`: Conditional question branching rules (`if_question_id`, `condition`, `value`, `then_question_id`).
6. `survey_sections`: Multi-page or titled section groupings.
7. `responses`: Response session records (`status`, `session_token`, `started_at`, `completed_at`, `user_id`).
8. `response_answers`: Question answers for a given response (`response_id`, `question_id`, `value`).
9. `survey_assignments`: Administrative assignment of surveys to respondents (`user_id`, `survey_id`).
10. `audit_logs`: Survey lifecycle event logs (`survey_id`, `action`, `created_at`).

---

## 3. Target Domain Model
The target EnrollNow domain model transforms the application into an enterprise clinical research participant operations platform (`Screen. Schedule. Engage.`):
- **Governance & Multi-Tenancy**: `organizations`, `sites`, `users`, `study_users`.
- **Study Protocol & Configuration**: `studies`, `study_sites`, `participant_statuses`, `study_custom_variables`, `study_recruitment_criteria`, `study_contact_relationships`, `study_events`, `bulk_task_groups`, `communication_templates`, `report_definitions`.
- **Participant Registry & Recruitment**: `participants`, `participant_studies`, `participant_variable_values`, `participant_contacts`, `participant_events`, `tasks`, `communication_logs`, `documents`, `participant_consents`.
- **Survey & Intake Engine**: `surveys`, `survey_versions`, `survey_sections`, `questions`, `question_options`, `logic_rules`, `survey_assignments`.
- **Submissions & Answers**: `responses`, `response_answers`.
- **Compliance & Audit**: `audit_logs`.

---

## 4. Target Table Inventory
The target schema comprises **33 normalized tables**:
1. `organizations` (Master)
2. `sites` (Master)
3. `users` (Extended Master)
4. `studies` (Domain Core)
5. `study_sites` (Junction)
6. `study_users` (Junction / Scoped Auth)
7. `study_recruitment_criteria` (Study Config / Recruitment Quotas)
8. `study_contact_relationships` (Study Config / Relationship Catalog)
9. `participant_statuses` (Study Config / Funnel Stages)
10. `study_custom_variables` (Study Config / Data Contract)
11. `study_events` (Study Config / Scheduling)
12. `bulk_task_groups` (Study Config / Automation)
13. `communication_templates` (Study Config / Comms)
14. `report_definitions` (Study Config / Analytics)
15. `participants` (Master Registry)
16. `participant_studies` (Transactional Enrollment Funnel)
17. `participant_variable_values` (Transactional Clinical Data)
18. `participant_contacts` (Transactional Contact Log)
19. `participant_events` (Transactional Calendar / Visits)
20. `tasks` (Transactional Staff Work Items)
21. `communication_logs` (Audit / Delivery History)
22. `documents` (Master / File Metadata)
23. `participant_consents` (Transactional / eSignature Compliance)
24. `surveys` (Extended Survey Engine)
25. `survey_versions` (Immutable Version Snapshots)
26. `survey_sections` (Pagination)
27. `questions` (Extended Question Engine)
28. `question_options` (Normalized Question Choices)
29. `logic_rules` (Extended Inclusion Logic & Branching)
30. `survey_assignments` (User Assignment Compatibility)
31. `responses` (Extended Intake Sessions)
32. `response_answers` (Normalized Answers)
33. `audit_logs` (Enterprise Audit Trail)

---

## 5. Existing Tables Reused
- `alembic_version`: Retained for schema migration tracking.
- `survey_sections`: Retained for multi-page section structure.
- `survey_assignments`: Retained for respondent assignment workflow.

---

## 6. Existing Tables Extended
- `users`: Added `organization_id` (FK), `first_name`, `last_name`, `phone`.
- `surveys`: Added `study_id` (FK), `is_global_submission`, `trigger_email_notification`, `enable_econsent_countersign`, `require_recaptcha`, `definition_json`.
- `questions`: Added `custom_variable_id` (FK to `study_custom_variables.id`).
- `logic_rules`: Added `then_action` (`SHOW_QUESTION`, `SET_STATUS`), `then_status_id` (FK to `participant_statuses.id`), and explicit foreign keys on question references.
- `responses`: Added `survey_version_id` (FK), `study_id` (FK), `participant_id` (FK), `participant_study_id` (FK), `submission_type` (`INTERNAL` vs `EXTERNAL`).
- `response_answers`: Preserved normalized answer representation.
- `audit_logs`: Made `survey_id` nullable; added `study_id` (FK), `actor_user_id` (FK), `entity_type`, `entity_id`, `correlation_id`, `ip_address`, `details_json`.

---

## 7. Existing Tables Restructured
- None restructured in a breaking manner. All schema evolutions are purely additive.

---

## 8. Existing Tables Deprecated
- Zero tables deprecated. 100% backward compatibility preserved.

---

## 9. New Tables (24 New Entities)
- `organizations`, `sites`, `studies`, `study_sites`, `study_users`, `study_recruitment_criteria`, `study_contact_relationships`, `participant_statuses`, `study_custom_variables`, `study_events`, `bulk_task_groups`, `communication_templates`, `report_definitions`, `participants`, `participant_studies`, `participant_variable_values`, `participant_contacts`, `participant_events`, `tasks`, `communication_logs`, `documents`, `participant_consents`, `survey_versions`, `question_options`.

---

## 10. Relationships & Foreign Key Strategy
- **Composition / Child records**: Configured with `ON DELETE CASCADE` (e.g. `questions -> surveys`, `question_options -> questions`, `logic_rules -> surveys`, `response_answers -> responses`, `participant_variable_values -> participant_studies`, `participant_events -> participant_studies`, `participant_contacts -> participant_studies`).
- **Core Clinical & Subject Entities**: Configured with `ON DELETE RESTRICT` to prevent accidental loss of human subject records (e.g. `participant_studies -> participants`, `participant_studies -> studies`, `participant_studies -> participant_statuses`, `communication_logs -> participants`, `participant_consents -> participant_studies`).
- **Optional Context References**: Configured with `ON DELETE SET NULL` (e.g. `responses.user_id`, `surveys.study_id`, `users.organization_id`, `audit_logs.actor_user_id`).

---

## 11. Primary Key Strategy
- Consistent, surrogate auto-incrementing integer identifiers (`id`) backed by PostgreSQL sequences (`nextval`) across all tables.
- Natural business identifiers (e.g. `studies.short_name`, `participants.email`, `organizations.code`, `surveys.public_token`) are strictly decoupled from technical PKs and enforced via unique constraints.

---

## 12. Foreign Key Strategy
- Every inter-entity association is enforced with an explicit database-level Foreign Key constraint using standard `snake_case` naming (`<entity>_id`).

---

## 13. Normalization Assessment
- **3NF Achieved**: All non-key columns depend directly on the primary key without transitive dependencies.
- **No Duplicate Person Data**:
  - Staff identities are stored exclusively in `users`.
  - Clinical trial subjects are stored exclusively in `participants`.
  - Transactional tables (`responses`, `tasks`, `consents`, `events`, `contacts`) reference surrogate foreign keys (`user_id`, `participant_id`, `participant_study_id`) rather than copying names, emails, or phone numbers.

---

## 14. Intentional Denormalization & Snapshots
Explicitly isolated and justified historical snapshots:
1. `communication_logs.recipient_address`: Destination address snapshot at time of delivery for non-repudiation.
2. `participant_consents.signature_data`: Immutable signature representation at time of signing.
3. `survey_versions.definition_json`: Immutable JSON snapshot of survey schema at time of publication.
4. `audit_logs.details_json`: Immutable JSON before/after state diff.

---

## 15. Audit & Versioning Strategy
- **Audit Logging**: `audit_logs` records actor ID (`actor_user_id`), target entity type and ID (`entity_type`, `entity_id`), action name, request correlation ID (`correlation_id`), client IP address, and JSON diff payload.
- **Survey Versioning**: `survey_versions` stores numbered, immutable versions when a survey is published, linking historical responses to the exact form version completed.

---

## 16. Index Strategy
- Unique indexes on natural keys (`organizations.code`, `sites.code`, `studies.short_name`, `participants.email`, `surveys.public_token`, `documents.storage_key`).
- Composite unique indexes on junction tables (`uq_study_users_study_user`, `uq_study_sites_study_site`, `uq_participant_studies_study_participant`, `uq_participant_statuses_study_name`, `uq_study_custom_variables_study_name`, `uq_part_var_study_variable`, `uq_survey_versions_survey_version`).
- B-tree indexes on high-frequency foreign keys, status columns, dates, and names (`participants(last_name, first_name)`, `responses.status`, `tasks.status`, `audit_logs(study_id, created_at)`).

---

## 17. Constraint Strategy
- `NOT NULL` constraints enforced on all required fields.
- `CHECK` constraints on status categories (`category IN ('POTENTIAL', 'ENROLLED')`), submission types (`submission_type IN ('INTERNAL', 'EXTERNAL')`), channels (`channel IN ('EMAIL', 'SMS')`), and positive sample sizes (`target_sample_size >= 0`).

---

## 18. Master & Reference Data
- Documented in `docs/database/MASTER_DATA_DESIGN.md`: Default Organization (`DEFAULT_ORG`), Default Site (`MAIN_SITE`), 5 Global Roles (`ADMIN`, `SITE_MANAGER`, `REGISTRY`, `STUDY_STAFF`, `USER`), 6 Standard Participant Statuses, and 5 Standard Clinical Custom Variables.

---

## 19. Alembic Migration Strategy
- Fully specified in `docs/database/ALEMBIC_MIGRATION_PLAN.md` and implemented in `alembic/versions/0006_enrollnow_core_schema.py`.
- Additive evolution from `0005_survey_assignments` to `0006_enrollnow_core_schema` with complete reversible `downgrade()`.

---

## 20. Data Migration Strategy
- Documented in `docs/database/CURRENT_TO_TARGET_MAPPING.md`. Existing surveys default to `study_id = NULL` (legacy standalone mode); existing users retain `'USER'` or `'ADMIN'` roles; existing response answers remain intact.

---

## 21. SQLAlchemy Model Changes
- Implemented modular SQLAlchemy 2.0 declarative models:
  - `app/models/organization.py`: `Organization`, `Site`
  - `app/models/study.py`: `Study`, `StudySite`, `StudyUser`, `ParticipantStatus`, `StudyCustomVariable`, `StudyRecruitmentCriterion`, `StudyContactRelationship`, `StudyEvent`, `BulkTaskGroup`, `CommunicationTemplate`, `ReportDefinition`
  - `app/models/participant.py`: `Participant`, `ParticipantStudy`, `ParticipantVariableValue`, `ParticipantContact`, `ParticipantEvent`, `Task`, `CommunicationLog`, `Document`, `ParticipantConsent`
  - `app/models/user.py`: Extended `User`
  - `app/models/survey.py`: Extended `Survey`, `SurveyVersion`, `Question`, `QuestionOption`, `LogicRule`, `SurveySection`
  - `app/models/response.py`: Extended `Response`, `ResponseAnswer`
  - `app/models/audit.py`: Extended `AuditLog`
  - `app/models/__init__.py`: Complete model registry for Alembic discovery.

---

## 22. Tests
- Automated database test suite created in `backend/tests/test_database_foundation.py` verifying:
  - Metadata table registration across all 33 tables.
  - Foreign key navigation across the full relational graph.
  - Unique constraint enforcement (IntegrityError raised on duplicate enrollment).
  - Negative composite integrity testing (IntegrityError raised on cross-study status assignment).
  - Deletion cascades and soft reference handling.

---

## 23. Open Questions (Cataloged in `DATABASE_OPEN_QUESTIONS.md`)
1. Multi-Organization Federation (TBD / Open Decision).
2. Participant Multi-Study Participation Policy enforcement nuances.
3. eConsent Counter-Signing approval workflow details.
4. Global Participant Variable deduplication and conflict resolution strategy.

---

## 24. Risks & Mitigations
- *Risk*: PII exposure in clinical participant records.
  - *Mitigation*: Subject PII is isolated in `participants` with explicit index access; transactional tables store only surrogate integer IDs.
- *Risk*: Data corruption during multi-stage survey updates.
  - *Mitigation*: Versioning via `survey_versions` preserves immutable form snapshots.

---

## 25. Tables That Must NOT Be Created (Unjustified Speculative Tables)
The following tables are **explicitly excluded** because they are not supported by the official requirements:
- ❌ `billing_invoices` / `subscriptions`: Financial / payment processing is out of scope.
- ❌ `electronic_health_records` / `ehr_sync_logs`: External FHIR/HL7 EHR synchronization is not in Phase 1.
- ❌ `ai_prompt_history_deep_logs`: Unnecessary specialized table; handled via `audit_logs`.
- ❌ `participant_biomarkers` / `lab_specimens`: Speculative clinical data; handled cleanly via dynamic `study_custom_variables` and `participant_variable_values`.

---

## 26. Recommended Implementation Sequence
1. **Phase 1 (Completed & Finalized)**: Database Architecture, Normalized Data Model, Data Dictionary, ERD, Alembic Migration 0006, SQLAlchemy Models, Database Tests, and Comprehensive Audit Review.
2. **Phase 2**: Core Study Protocol & Statuses Management API & UI.
3. **Phase 3**: Participant Registry & Enrollment Pipeline Services.
4. **Phase 4**: Survey Creator V2 & Custom Variable Linkage Integration.
5. **Phase 5**: Public Intake Pipeline, Status Auto-Transition & eConsent Execution.
