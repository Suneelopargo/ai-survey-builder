# EnrollNow Database Freeze Decision Document

## 1. What Was Audited
We conducted a comprehensive, independent audit of the **EnrollNow** database foundation across:
- **Business Requirements**: All 70 functional requirements (`FUNC-001` to `FUNC-070`) from `EnrollNow_Functional_Scope_Annex_Draft.docx`.
- **Relational Schema**: 33 target tables across bounded contexts (Governance, Protocol, Participant Registry, Survey Engine, Audit).
- **ORM Models**: 33 declarative SQLAlchemy 2.0 models in `backend/app/models/`.
- **Migrations**: Alembic revisions `0001` through `0006_enrollnow_core_schema.py`.
- **Cross-Study Referential Integrity**: Structural analysis of study-scoped relational boundaries and constraint enforcement.
- **Automated Test Suite**: Regression, characterization, API, lifecycle, and negative integrity tests in `backend/tests/`.

---

## 2. What Was Verified
1. **Metadata Registration**: Clean import of `app.models` registering exactly 33 tables in `Base.metadata.tables`.
2. **Schema ↔ Model Consistency**: 100% column-by-column alignment between SQLAlchemy models and migration `0006_enrollnow_core_schema.py`.
3. **Data Compatibility**: Zero destructive DDL against `latestdb08212026.sql`; legacy standalone surveys remain operational with `study_id = NULL`.
4. **Study Header Attributes**: `header_url` and `header_url_label` persisted on `studies` (`FUNC-010`).
5. **Requirement Coverage**: Honest classification of 56 Database Fully Supported requirements vs 14 Application Logic / Workflow capabilities (0 database gaps).

---

## 3. What Is Database-Enforced
- **Cross-Study Status Assignment**: Blocked by composite FK `fk_part_studies_status_study` on `participant_studies(status_id, study_id) -> participant_statuses(id, study_id)`.
- **Cross-Study Site Assignment**: Blocked by composite FK `fk_part_studies_site_study` on `participant_studies(study_id, site_id) -> study_sites(study_id, site_id)`.
- **Cross-Study Task Assignment**: Blocked by composite FK `fk_tasks_participant_study_scope` on `tasks(participant_study_id, study_id) -> participant_studies(id, study_id)`.
- **Duplicate Participant Enrollment**: Blocked by `UniqueConstraint("study_id", "participant_id")` on `participant_studies`.
- **3NF Anti-Duplication Rule**: Staff identities reside exclusively in `users`; participant identities reside exclusively in `participants`.
- **Historical Immutability Snapshots**: `communication_logs.recipient_address`, `participant_consents.signature_data`, `survey_versions.definition_json`, `audit_logs.details_json`.

---

## 4. What Is Application-Enforced
- **Participant Custom Variables (`participant_variable_values`)**: Application validates variable mapping against study or global registry scope (`is_global=True`), accommodating cross-study registry variables.
- **Participant Scheduled Events (`participant_events`)**: Appointment booking service validates event definitions against study protocol during scheduling.
- **Participant Consents (`participant_consents`)**: eConsent workflow service validates survey form assignment against study protocol.
- **Survey Branching & Logic Rules (`logic_rules`)**: Intake engine executes conditional rules (`SET_STATUS`, `SHOW_QUESTION`) at runtime.
- **Communication Dispatch (`communication_logs`)**: Auto-send cron/worker evaluates template trigger offsets (`days_after_event`) and dispatches via SMTP/SMS.
- **Reporting Aggregation (`report_definitions`)**: Report Builder service executes dynamic multi-dimensional queries.

---

## 5. What Remains Open (from `DATABASE_OPEN_QUESTIONS.md`)
1. Multi-Organization Federation (POC uses default org/site).
2. Multi-study concurrent participation policy enforcement.
3. eConsent counter-signing approval workflows.
4. Global participant variable conflict resolution strategy.

---

## 6. Test Results
- **Command**: `python -c "import sys, pytest; sys.path.insert(0, 'backend'); sys.exit(pytest.main(['backend/tests', '-v']))"`
- **Total Tests**: 27
- **Passed**: 27
- **Failed**: 0
- **Pass Rate**: 100%

---

## 7. Migration Status
- Target Revision: `0006_enrollnow_core_schema.py`
- Chain: `0001` → `0002` → `0003` → `0004` → `0005` → `0006`
- Nature: Purely additive, zero destructive operations, complete reversible `downgrade()`.

---

## 8. Final Freeze Decision

$$\mathbf{A.\ FREEZE\ DATABASE\ —\ READY\ FOR\ TEAM\ DEVELOPMENT}$$

The database foundation is architecturally sound, normalized, referentially integral, and proven by executable tests. It is approved to freeze and hand off to the feature development team.
