# Alembic Migration Blueprint & Execution Plan

## 1. Migration Overview

The migration blueprint transitions the active schema from revision `0005_survey_assignments` to the complete normalized **EnrollNow** database schema with **zero downtime, zero destructive changes, and 100% existing data preservation**.

---

## 2. Migration Sequence

```
Current Schema:
0001_initial_schema
  ↓
0002_legacy_schema_compatibility
  ↓
0003_users_auth
  ↓
0004_response_user
  ↓
0005_survey_assignments (HEAD)
  ↓
Target Migration:
0006_enrollnow_core_schema (Target Revision)
```

---

## 3. Migration Specification: `0006_enrollnow_core_schema`

- **Revision ID**: `0006_enrollnow_core_schema`
- **Revises**: `0005_survey_assignments`
- **Down Revision**: `0005_survey_assignments`

### 3.1 Step 1: Create Independent Master & Governance Tables
1. `organizations`: `id`, `name`, `code` (UNIQUE), `is_active`, `created_at`.
2. `sites`: `id`, `organization_id` (FK `organizations.id`), `name`, `code` (UNIQUE), `time_zone`, `is_active`, `created_at`.
3. `studies`: `id`, `short_name` (UNIQUE), `full_name`, `irb_number`, `description`, `status`, `target_sample_size`, `recruitment_start_date`, `recruitment_end_date`, `multi_study_participation_allowed`, `created_at`, `updated_at`.
4. `study_sites`: `id`, `study_id` (FK `studies.id`), `site_id` (FK `sites.id`), `status`, UNIQUE `(study_id, site_id)`.
5. `study_users`: `id`, `study_id` (FK `studies.id`), `user_id` (FK `users.id`), `role`, `is_active`, `created_at`, UNIQUE `(study_id, user_id)`.
6. `documents`: `id`, `file_name`, `storage_key` (UNIQUE), `content_type`, `file_size_bytes`, `checksum_sha256`, `created_at`.

### 3.2 Step 2: Create Study Protocol Configuration Tables
7. `participant_statuses`: `id`, `study_id` (FK `studies.id`), `name`, `category`, `is_active_in_study`, `is_default`, `display_order`, UNIQUE `(study_id, name)`.
8. `study_custom_variables`: `id`, `study_id` (FK `studies.id`), `name`, `data_type`, `is_global`, `is_consent`, `is_blind`, `options_json`, `description`, UNIQUE `(study_id, name)`.
9. `study_events`: `id`, `study_id` (FK `studies.id`), `title`, `duration_minutes`, `relative_to_event_id` (FK `study_events.id`), `display_order`.
10. `bulk_task_groups`: `id`, `study_id` (FK `studies.id`), `name`, `trigger_event_id` (FK `study_events.id`).
11. `communication_templates`: `id`, `study_id` (FK `studies.id`), `name`, `channel`, `subject`, `body_template`, `trigger_event_id` (FK `study_events.id`), `days_after_event`.

### 3.3 Step 3: Create Participant Registry & Pipeline Tables
12. `participants`: `id`, `first_name`, `last_name`, `email` (UNIQUE), `phone`, `date_of_birth`, `sex_gender`, `ethnicity`, `race`, `contact_preference`, `availability_status`, `created_at`, `updated_at`.
13. `participant_studies`: `id`, `participant_id` (FK `participants.id`), `study_id` (FK `studies.id`), `site_id` (FK `sites.id`), `study_participant_id`, `stage`, `status_id` (FK `participant_statuses.id`), `recruitment_source`, `enrolled_at`, `withdrawn_at`, `created_at`, `updated_at`, UNIQUE `(study_id, participant_id)`.
14. `participant_variable_values`: `id`, `participant_study_id` (FK `participant_studies.id`), `custom_variable_id` (FK `study_custom_variables.id`), `response_id` (FK `responses.id`), `value`, `updated_at`, UNIQUE `(participant_study_id, custom_variable_id)`.
15. `participant_events`: `id`, `participant_study_id` (FK `participant_studies.id`), `study_event_id` (FK `study_events.id`), `scheduled_at`, `status`, `completed_at`.
16. `tasks`: `id`, `study_id` (FK `studies.id`), `participant_study_id` (FK `participant_studies.id`), `assigned_to_user_id` (FK `users.id`), `title`, `status`, `due_date`, `created_at`.
17. `communication_logs`: `id`, `study_id` (FK `studies.id`), `participant_id` (FK `participants.id`), `template_id` (FK `communication_templates.id`), `recipient_address`, `channel`, `status`, `sent_at`.
18. `participant_consents`: `id`, `participant_study_id` (FK `participant_studies.id`), `survey_id` (FK `surveys.id`), `signature_data`, `signed_at`, `counter_signed_by_user_id` (FK `users.id`), `counter_signed_at`, `pdf_document_id` (FK `documents.id`).

### 3.4 Step 4: Create Survey Versioning & Question Options Tables
19. `survey_versions`: `id`, `survey_id` (FK `surveys.id`), `version_number`, `definition_json`, `status`, `published_at`, `published_by_user_id` (FK `users.id`), UNIQUE `(survey_id, version_number)`.
20. `question_options`: `id`, `question_id` (FK `questions.id`), `label`, `value`, `position`.

### 3.5 Step 5: Extend Existing Application Tables
21. **`users`**: Add columns `organization_id` (FK `organizations.id`), `first_name`, `last_name`, `phone`.
22. **`surveys`**: Add columns `study_id` (FK `studies.id`), `is_global_submission` (default `false`), `trigger_email_notification` (default `false`), `enable_econsent_countersign` (default `false`), `require_recaptcha` (default `false`), `definition_json` (default `'{}'`).
23. **`questions`**: Add column `custom_variable_id` (FK `study_custom_variables.id`).
24. **`logic_rules`**: Add columns `then_action` (default `'SHOW_QUESTION'`), `then_status_id` (FK `participant_statuses.id`).
25. **`responses`**: Add columns `survey_version_id` (FK `survey_versions.id`), `study_id` (FK `studies.id`), `participant_id` (FK `participants.id`), `participant_study_id` (FK `participant_studies.id`), `submission_type` (default `'EXTERNAL'`).
26. **`audit_logs`**: Alter `survey_id` to be nullable; add columns `study_id` (FK `studies.id`), `actor_user_id` (FK `users.id`), `entity_type` (default `'SURVEY'`), `entity_id`, `correlation_id`, `ip_address`, `details_json` (default `'{}'`).

---

## 4. Rollback & Downgrade Safety
- The migration defines an explicit `downgrade()` removing newly added columns and dropping newly created tables in reverse dependency order, leaving existing survey builder tables in their pristine 0005 state.
