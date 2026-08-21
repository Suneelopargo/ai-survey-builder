# Current → Target Database Mapping & Migration Logic

## 1. Overview

This document maps every existing table and column from the baseline schema (`latestdb08212026.sql`) to the target EnrollNow relational schema. 

Every existing table and column is fully accounted for with zero silent data loss.

---

## 2. Table-by-Table Column Mapping

### 2.1 Table: `users`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `users` | `id` | **KEEP** | Unchanged primary key sequence. |
| `email` | `users` | `email` | **KEEP** | Unchanged unique email. |
| `password_hash` | `users` | `password_hash` | **KEEP** | Unchanged Argon2 password hash. |
| `role` | `users` | `role` | **EXTEND** | Existing `'ADMIN'` and `'USER'` values preserved; new roles supported (`'SITE_MANAGER'`, `'REGISTRY'`). |
| `is_active` | `users` | `is_active` | **KEEP** | Unchanged boolean flag. |
| `created_at` | `users` | `created_at` | **KEEP** | Unchanged creation timestamp. |
| *(NEW)* | `users` | `organization_id` | **ADD** | Nullable FK to `organizations.id`. |
| *(NEW)* | `users` | `first_name` | **ADD** | Nullable string for staff user profile. |
| *(NEW)* | `users` | `last_name` | **ADD** | Nullable string for staff user profile. |
| *(NEW)* | `users` | `phone` | **ADD** | Nullable contact phone number. |

---

### 2.2 Table: `surveys`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `surveys` | `id` | **KEEP** | Unchanged primary key sequence. |
| `title` | `surveys` | `title` | **KEEP** | Unchanged survey title. |
| `description` | `surveys` | `description` | **KEEP** | Unchanged survey description. |
| `status` | `surveys` | `status` | **KEEP** | Unchanged status (`DRAFT`, `PUBLISHED`, `ARCHIVED`). |
| `anonymous_responses` | `surveys` | `anonymous_responses` | **KEEP** | Unchanged boolean flag. |
| `allow_multiple_responses` | `surveys` | `allow_multiple_responses` | **KEEP** | Unchanged boolean flag. |
| `show_progress_bar` | `surveys` | `show_progress_bar` | **KEEP** | Unchanged boolean flag. |
| `thank_you_message` | `surveys` | `thank_you_message` | **KEEP** | Unchanged message text. |
| `public_token` | `surveys` | `public_token` | **KEEP** | Unchanged unique token. |
| `created_at` | `surveys` | `created_at` | **KEEP** | Unchanged creation timestamp. |
| `updated_at` | `surveys` | `updated_at` | **KEEP** | Unchanged update timestamp. |
| *(NEW)* | `surveys` | `study_id` | **ADD** | Nullable FK to `studies.id` (legacy surveys have `NULL`). |
| *(NEW)* | `surveys` | `is_global_submission` | **ADD** | Default `false`. |
| *(NEW)* | `surveys` | `trigger_email_notification` | **ADD** | Default `false`. |
| *(NEW)* | `surveys` | `enable_econsent_countersign` | **ADD** | Default `false`. |
| *(NEW)* | `surveys` | `require_recaptcha` | **ADD** | Default `false`. |
| *(NEW)* | `surveys` | `definition_json` | **ADD** | Default `'{}'`; stores SurveyJS schema. |

---

### 2.3 Table: `questions`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `questions` | `id` | **KEEP** | Unchanged primary key sequence. |
| `survey_id` | `questions` | `survey_id` | **KEEP** | Unchanged FK to `surveys.id`. |
| `position` | `questions` | `position` | **KEEP** | Unchanged sequence index. |
| `type` | `questions` | `type` | **KEEP** | Unchanged type string. |
| `text` | `questions` | `text` | **KEEP** | Unchanged question text. |
| `required` | `questions` | `required` | **KEEP** | Unchanged boolean flag. |
| `options_json` | `questions` | `options_json` | **KEEP** | Retained for backward compatibility. |
| *(NEW)* | `questions` | `custom_variable_id` | **ADD** | Nullable FK to `study_custom_variables.id`. |

---

### 2.4 Table: `logic_rules`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `logic_rules` | `id` | **KEEP** | Unchanged primary key sequence. |
| `survey_id` | `logic_rules` | `survey_id` | **KEEP** | Unchanged FK to `surveys.id`. |
| `if_question_id` | `logic_rules` | `if_question_id` | **EXTEND** | Explicit FK constraint added to `questions.id`. |
| `condition` | `logic_rules` | `condition` | **KEEP** | Unchanged condition operator. |
| `value` | `logic_rules` | `value` | **KEEP** | Unchanged comparison value. |
| `then_question_id` | `logic_rules` | `then_question_id` | **EXTEND** | Made nullable; explicit FK to `questions.id`. |
| *(NEW)* | `logic_rules` | `then_action` | **ADD** | Default `'SHOW_QUESTION'`; supports `'SET_STATUS'`. |
| *(NEW)* | `logic_rules` | `then_status_id` | **ADD** | Nullable FK to `participant_statuses.id`. |

---

### 2.5 Table: `survey_sections`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `survey_sections` | `id` | **KEEP** | Unchanged primary key sequence. |
| `survey_id` | `survey_sections` | `survey_id` | **KEEP** | Unchanged FK to `surveys.id`. |
| `title` | `survey_sections` | `title` | **KEEP** | Unchanged section title. |
| `description` | `survey_sections` | `description` | **KEEP** | Unchanged description. |
| `position` | `survey_sections` | `position` | **KEEP** | Unchanged position index. |

---

### 2.6 Table: `responses`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `responses` | `id` | **KEEP** | Unchanged primary key sequence. |
| `survey_id` | `responses` | `survey_id` | **KEEP** | Unchanged FK to `surveys.id`. |
| `status` | `responses` | `status` | **KEEP** | Unchanged status string. |
| `session_token` | `responses` | `session_token` | **KEEP** | Unchanged session token. |
| `started_at` | `responses` | `started_at` | **KEEP** | Unchanged start timestamp. |
| `completed_at` | `responses` | `completed_at` | **KEEP** | Unchanged completion timestamp. |
| `user_id` | `responses` | `user_id` | **KEEP** | Unchanged FK to `users.id` (`SET NULL`). |
| *(NEW)* | `responses` | `survey_version_id` | **ADD** | Nullable FK to `survey_versions.id`. |
| *(NEW)* | `responses` | `study_id` | **ADD** | Nullable FK to `studies.id`. |
| *(NEW)* | `responses` | `participant_id` | **ADD** | Nullable FK to `participants.id`. |
| *(NEW)* | `responses` | `participant_study_id` | **ADD** | Nullable FK to `participant_studies.id`. |
| *(NEW)* | `responses` | `submission_type` | **ADD** | Default `'EXTERNAL'`; supports `'INTERNAL'`. |

---

### 2.7 Table: `response_answers`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `response_answers` | `id` | **KEEP** | Unchanged primary key sequence. |
| `response_id` | `response_answers` | `response_id` | **KEEP** | Unchanged FK to `responses.id`. |
| `question_id` | `response_answers` | `question_id` | **KEEP** | Unchanged FK to `questions.id`. |
| `value` | `response_answers` | `value` | **KEEP** | Unchanged answer value string. |

---

### 2.8 Table: `survey_assignments`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `survey_assignments` | `id` | **KEEP** | Unchanged primary key sequence. |
| `user_id` | `survey_assignments` | `user_id` | **KEEP** | Unchanged FK to `users.id`. |
| `survey_id` | `survey_assignments` | `survey_id` | **KEEP** | Unchanged FK to `surveys.id`. |
| `assigned_at` | `survey_assignments` | `assigned_at` | **KEEP** | Unchanged timestamp. |

---

### 2.9 Table: `audit_logs`
| Current Column | Target Table | Target Column | Action | Transformation / Migration Rule |
| :--- | :--- | :--- | :---: | :--- |
| `id` | `audit_logs` | `id` | **KEEP** | Unchanged primary key sequence. |
| `survey_id` | `audit_logs` | `survey_id` | **EXTEND** | Made nullable (`SET NULL`). |
| `action` | `audit_logs` | `action` | **KEEP** | Unchanged action string. |
| `created_at` | `audit_logs` | `created_at` | **KEEP** | Unchanged timestamp. |
| *(NEW)* | `audit_logs` | `study_id` | **ADD** | Nullable FK to `studies.id`. |
| *(NEW)* | `audit_logs` | `actor_user_id` | **ADD** | Nullable FK to `users.id`. |
| *(NEW)* | `audit_logs` | `entity_type` | **ADD** | Default `'SURVEY'`; supports `'STUDY'`, `'PARTICIPANT'`, `'CONSENT'`. |
| *(NEW)* | `audit_logs` | `entity_id` | **ADD** | Target entity technical ID. |
| *(NEW)* | `audit_logs` | `correlation_id` | **ADD** | Nullable correlation ID. |
| *(NEW)* | `audit_logs` | `ip_address` | **ADD** | Client IP address string. |
| *(NEW)* | `audit_logs` | `details_json` | **ADD** | Default `'{}'`. |

---

## 3. New Entities Summary

| New Table | Category | Purpose | Dependencies |
| :--- | :--- | :--- | :--- |
| `organizations` | Master / Reference | Sponsoring research organizations | None |
| `sites` | Master / Reference | Clinical research trial sites | `organizations` |
| `study_users` | Junction / Scoped Auth | Study staff role assignment | `studies`, `users` |
| `studies` | Domain Core | Clinical protocols and recruitment targets | None |
| `study_sites` | Junction | Multi-site study participation | `studies`, `sites` |
| `participant_statuses`| Reference / Config | Study recruitment statuses & stages | `studies` |
| `study_custom_variables`| Reference / Config | Custom study variables & data contracts | `studies` |
| `participants` | Domain Core | Master participant registry (`/registry`) | None |
| `participant_studies` | Junction / Transactional | Participant study enrollment & funnel | `participants`, `studies`, `participant_statuses`, `sites` |
| `participant_variable_values`| Transactional | Evaluated custom variable profile data | `participant_studies`, `study_custom_variables`, `responses` |
| `survey_versions` | Versioning / Audit | Immutable published survey snapshots | `surveys`, `users` |
| `question_options` | Reference / Config | Normalized question options | `questions` |
| `study_events` | Configuration | Protocol visit scheduling types | `studies` |
| `participant_events` | Transactional | Scheduled / completed participant visits | `participant_studies`, `study_events` |
| `tasks` | Transactional | Staff work items and task tracking | `studies`, `participant_studies`, `users` |
| `bulk_task_groups` | Configuration | Automated task trigger groups | `studies`, `study_events` |
| `communication_templates`| Configuration | Email and SMS templates with variables | `studies`, `study_events` |
| `communication_logs` | Audit / History | Outbound message delivery audit trail | `studies`, `participants`, `communication_templates` |
| `documents` | Master / Metadata | Uploaded and generated PDF documents | None |
| `participant_consents` | Transactional / Audit | Patient eSignatures and countersignatures | `participant_studies`, `surveys`, `users`, `documents` |
