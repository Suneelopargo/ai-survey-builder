# EnrollNow Complete Data Dictionary

This document specifies the target PostgreSQL relational schema for the EnrollNow platform.

---

## 1. Domain: Multi-Tenancy, Sites & Staff

### 1.1 Table: `organizations`
- **Purpose**: Represents sponsor institutions, health networks, or research organizations.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical unique identifier. |
| `name` | VARCHAR(255) | No | — | — | — | Name of the organization / institution. |
| `code` | VARCHAR(50) | No | — | — | UNIQUE, Indexed | Unique organizational business code. |
| `is_active` | BOOLEAN | No | `true` | — | — | Active status flag. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Creation timestamp. |

---

### 1.2 Table: `sites`
- **Purpose**: Physical or virtual clinical trial research sites operating under an organization.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical unique identifier. |
| `organization_id` | INTEGER | No | — | FK | `organizations.id` (`RESTRICT`) | Owning organization reference. |
| `name` | VARCHAR(255) | No | — | — | — | Site name (e.g., "Main Hospital Clinical Unit"). |
| `code` | VARCHAR(50) | No | — | — | UNIQUE, Indexed | Site code. |
| `time_zone` | VARCHAR(50) | No | `'UTC'` | — | — | Site local time zone (e.g. `America/New_York`). |
| `is_active` | BOOLEAN | No | `true` | — | — | Active site status. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Creation timestamp. |

---

### 1.3 Table: `users`
- **Purpose**: System staff, administrators, investigators, and study coordinators.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `organization_id` | INTEGER | Yes | `NULL` | FK | `organizations.id` (`SET NULL`) | Organization reference. |
| `email` | VARCHAR(255) | No | — | — | UNIQUE, Indexed | User login email. |
| `password_hash` | VARCHAR(255) | No | — | — | — | Argon2 password hash. |
| `role` | VARCHAR(50) | No | `'USER'` | — | Indexed | Global role (`ADMIN`, `SITE_MANAGER`, `REGISTRY`, `STUDY_STAFF`, `USER`). |
| `first_name` | VARCHAR(100) | Yes | `NULL` | — | — | User first name. |
| `last_name` | VARCHAR(100) | Yes | `NULL` | — | — | User last name. |
| `phone` | VARCHAR(50) | Yes | `NULL` | — | — | Contact phone. |
| `is_active` | BOOLEAN | No | `true` | — | — | User active status flag. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Account creation timestamp. |

---

### 1.4 Table: `study_users`
- **Purpose**: Junction table granting study-scoped staff roles and permissions.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Target study. |
| `user_id` | INTEGER | No | — | FK | `users.id` (`CASCADE`) | Target user. |
| `role` | VARCHAR(50) | No | `'STUDY_STAFF'` | — | — | Study-level role (e.g. `COORDINATOR`, `INVESTIGATOR`). |
| `is_active` | BOOLEAN | No | `true` | — | — | Active assignment status. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Assignment timestamp. |

- **Unique Constraint**: `uq_study_users_study_user` (`study_id`, `user_id`).

---

## 2. Domain: Studies & Protocol Configuration

### 2.1 Table: `studies`
- **Purpose**: Clinical research study protocols and recruitment targets.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `short_name` | VARCHAR(100) | No | — | — | UNIQUE, Indexed | Short study name (e.g., "Amit Demo", "DEMO MJP"). |
| `full_name` | VARCHAR(255) | Yes | `NULL` | — | — | Protocol full study name. |
| `irb_number` | VARCHAR(100) | Yes | `NULL` | — | Indexed | Institutional Review Board protocol number. |
| `description` | TEXT | No | `''` | — | — | Study synopsis. |
| `status` | VARCHAR(30) | No | `'ACTIVE'` | — | Indexed | Study status (`ACTIVE`, `COMPLETED`, `PAUSED`, `ARCHIVED`). |
| `target_sample_size`| INTEGER | No | `0` | — | Check `>= 0` | Target recruitment sample size (N). |
| `recruitment_start_date`| DATE | Yes | `NULL` | — | — | Recruitment start date. |
| `recruitment_end_date`| DATE | Yes | `NULL` | — | — | Recruitment completion date. |
| `multi_study_participation_allowed`| BOOLEAN | No | `true` | — | — | Whether participants can join other concurrent studies. |
| `calendar_type` | VARCHAR(50) | Yes | `NULL` | — | — | Study calendar integration type (`Google`, `Outlook`). |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Created timestamp. |
| `updated_at` | TIMESTAMPTZ | No | `now()` | — | — | Updated timestamp. |

---

### 2.2 Table: `study_sites`
- **Purpose**: Junction table linking studies to participating clinical research sites.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Study reference. |
| `site_id` | INTEGER | No | — | FK | `sites.id` (`CASCADE`) | Site reference. |
| `status` | VARCHAR(30) | No | `'ACTIVE'` | — | — | Site participation status. |

- **Unique Constraint**: `uq_study_sites_study_site` (`study_id`, `site_id`).

---

### 2.3 Table: `participant_statuses`
- **Purpose**: Study-specific recruitment pipeline statuses and stages.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Owning study. |
| `name` | VARCHAR(100) | No | — | — | — | Status name (e.g. `Screen Pass`, `Screen Fail`, `Interested`). |
| `category` | VARCHAR(30) | No | `'POTENTIAL'` | — | Check in (`'POTENTIAL'`, `'ENROLLED'`) | Pipeline category stage. |
| `is_active_in_study`| BOOLEAN | No | `false` | — | — | Active in study indicator. |
| `is_default` | BOOLEAN | No | `false` | — | — | Default landing status for new intake. |
| `display_order` | INTEGER | No | `0` | — | — | Display order sequence. |

- **Unique Constraints**: `uq_participant_statuses_study_name` (`study_id`, `name`), `uq_participant_statuses_id_study` (`id`, `study_id`).

---

### 2.4 Table: `study_custom_variables`
- **Purpose**: Custom study variables acting as data contracts with survey questions.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Owning study. |
| `name` | VARCHAR(100) | No | — | — | — | Variable name (e.g. `Smoker`, `Diabetes_`). |
| `data_type` | VARCHAR(50) | No | `'SINGLE_SELECT'`| — | — | Data type (`SINGLE_SELECT`, `MULTI_SELECT`, `TEXT`, `NUMBER`, `BOOLEAN`, `DATE`). |
| `is_global` | BOOLEAN | No | `false` | — | — | Global registry variable indicator. |
| `is_consent` | BOOLEAN | No | `false` | — | — | Consent variable flag. |
| `is_blind` | BOOLEAN | No | `false` | — | — | Blinded study data flag. |
| `options_json` | TEXT | No | `'[]'` | — | — | JSON list of available select choices. |
| `description` | TEXT | No | `''` | — | — | Variable description / prompt notes. |

- **Unique Constraints**: `uq_study_custom_variables_study_name` (`study_id`, `name`), `uq_study_custom_variables_id_study` (`id`, `study_id`).

---

### 2.5 Table: `study_recruitment_criteria`
- **Purpose**: Specific recruitment quotas and target criteria rows (FUNC-018 - FUNC-021).
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Owning study. |
| `criterion_type` | VARCHAR(50) | No | — | — | Indexed | Criterion group (`AGE`, `SEX_GENDER`, `RACE_ETHNICITY`). |
| `name` | VARCHAR(100) | No | — | — | — | Criterion name (e.g. `Adults 18-65`, `Female`, `Hispanic`). |
| `sample_size` | INTEGER | No | `0` | — | Check `>= 0` | Target quota count. |
| `min_age` | INTEGER | Yes | `NULL` | — | — | Minimum age limit (if age criterion). |
| `max_age` | INTEGER | Yes | `NULL` | — | — | Maximum age limit (if age criterion). |

---

### 2.6 Table: `study_contact_relationships`
- **Purpose**: Configurable study contact relationship catalog (FUNC-024).
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Owning study. |
| `name` | VARCHAR(100) | No | — | — | — | Relationship name (e.g. `Child's Other Parent`, `Parent/Guardian`, `Spouse`). |
| `is_default` | BOOLEAN | No | `false` | — | — | Default selection flag. |

- **Unique Constraint**: `uq_study_contact_relationships_study_name` (`study_id`, `name`).

---

### 2.7 Table: `study_events`
- **Purpose**: Protocol scheduling event definitions (Intake, Screening Call, Consent Visit).
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Owning study. |
| `title` | VARCHAR(100) | No | — | — | — | Event name. |
| `duration_minutes` | INTEGER | No | `30` | — | — | Expected visit duration. |
| `relative_to_event_id`| INTEGER | Yes | `NULL` | FK | `study_events.id` (`SET NULL`) | Preceding event for relative scheduling. |
| `display_order` | INTEGER | No | `0` | — | — | Sequence order. |

- **Unique Constraint**: `uq_study_events_id_study` (`id`, `study_id`).

---

### 2.8 Table: `bulk_task_groups`
- **Purpose**: Pre-configured task templates auto-created upon survey or event triggers.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Study reference. |
| `name` | VARCHAR(100) | No | — | — | — | Bulk task group name. |
| `trigger_event_id` | INTEGER | Yes | `NULL` | FK | `study_events.id` (`SET NULL`) | Triggering event. |

---

### 2.9 Table: `communication_templates`
- **Purpose**: Email and SMS message templates with placeholder variables (`{{variable}}`).
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Study reference. |
| `name` | VARCHAR(100) | No | — | — | — | Template name. |
| `channel` | VARCHAR(20) | No | `'EMAIL'` | — | Check in (`'EMAIL'`, `'SMS'`) | Transmission channel. |
| `subject` | VARCHAR(255) | Yes | `NULL` | — | — | Email subject line. |
| `body_template` | TEXT | No | `''` | — | — | Drag-and-drop or formatted body template. |
| `trigger_event_id` | INTEGER | Yes | `NULL` | FK | `study_events.id` (`SET NULL`) | Auto-send triggering event. |
| `days_after_event` | INTEGER | No | `0` | — | — | Offset days after trigger. |

---

### 2.10 Table: `report_definitions`
- **Purpose**: Saved Report Builder configurations (FUNC-062 - FUNC-064).
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | Yes | `NULL` | FK | `studies.id` (`CASCADE`) | Target study. |
| `created_by_user_id`| INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | Creator staff user. |
| `name` | VARCHAR(255) | No | — | — | — | Report title. |
| `measure` | VARCHAR(100) | No | `'PARTICIPANT_COUNT'`| — | — | Selected aggregation measure. |
| `dimensions_json` | TEXT | No | `'[]'` | — | — | Selected breakdown dimensions. |
| `filters_json` | TEXT | No | `'[]'` | — | — | Report filter criteria. |
| `sort_json` | TEXT | No | `'{}'` | — | — | Sort configuration. |
| `is_pivot` | BOOLEAN | No | `false` | — | — | Pivot table display toggle. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Creation timestamp. |
| `updated_at` | TIMESTAMPTZ | No | `now()` | — | — | Last updated timestamp. |

---

## 3. Domain: Participant Registry & Study Enrollment

### 3.1 Table: `participants`
- **Purpose**: Site-wide participant registry (`/registry`) holding human subject profiles.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `first_name` | VARCHAR(100) | No | — | — | Indexed | Participant first name. |
| `last_name` | VARCHAR(100) | No | — | — | Indexed | Participant last name. |
| `email` | VARCHAR(255) | Yes | `NULL` | — | UNIQUE, Indexed | Participant email address. |
| `phone` | VARCHAR(50) | Yes | `NULL` | — | Indexed | Contact phone number. |
| `date_of_birth` | DATE | Yes | `NULL` | — | — | Date of birth. |
| `sex_gender` | VARCHAR(50) | Yes | `NULL` | — | — | Sex / gender (Female, Male, Other). |
| `ethnicity` | VARCHAR(50) | Yes | `NULL` | — | — | Ethnicity (Hispanic or Latino, Not Hispanic or Latino). |
| `race` | VARCHAR(50) | Yes | `NULL` | — | — | Race category (NIH/Census standard). |
| `contact_preference`| VARCHAR(50) | Yes | `'EMAIL'` | — | — | Preferred contact method (Email, Text, Phone). |
| `availability_status`| VARCHAR(50) | No | `'AVAILABLE'` | — | — | Registry availability (`AVAILABLE`, `IN_STUDY`, `DO_NOT_CONTACT`). |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Creation timestamp. |
| `updated_at` | TIMESTAMPTZ | No | `now()` | — | — | Last updated timestamp. |

---

### 3.2 Table: `participant_studies`
- **Purpose**: Junction table representing a participant's enrollment in a specific study.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `participant_id` | INTEGER | No | — | FK | `participants.id` (`RESTRICT`) | Registry participant reference. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`RESTRICT`) | Target study. |
| `site_id` | INTEGER | Yes | `NULL` | FK | `sites.id` (`SET NULL`) | Assigned clinical trial site. |
| `study_participant_id`| VARCHAR(100) | Yes | `NULL` | — | Indexed | Study-specific participant MRN / Subject code. |
| `stage` | VARCHAR(30) | No | `'POTENTIAL'` | — | Check in (`'POTENTIAL'`, `'ENROLLED'`) | Pipeline category stage. |
| `status_id` | INTEGER | No | — | FK | `participant_statuses.id` (`RESTRICT`) | Current recruitment status. |
| `recruitment_source`| VARCHAR(100) | Yes | `NULL` | — | — | Source (Ad, Referral, Self-submit, Registry). |
| `enrolled_at` | TIMESTAMPTZ | Yes | `NULL` | — | — | Date moved from Potential to Enrolled. |
| `withdrawn_at` | TIMESTAMPTZ | Yes | `NULL` | — | — | Date withdrawn or completed. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Enrollment record created at. |
| `updated_at` | TIMESTAMPTZ | No | `now()` | — | — | Last updated timestamp. |

- **Composite Constraints**:
  - `uq_participant_studies_study_participant` (`study_id`, `participant_id`)
  - `uq_participant_studies_id_study` (`id`, `study_id`)
  - `fk_part_studies_status_study`: `(status_id, study_id)` -> `participant_statuses(id, study_id)` (`ON DELETE RESTRICT`)
  - `fk_part_studies_site_study`: `(study_id, site_id)` -> `study_sites(study_id, site_id)` (`ON DELETE RESTRICT`)

---

### 3.3 Table: `participant_variable_values`
- **Purpose**: Evaluated study custom variable values for a participant's study profile.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `participant_study_id`| INTEGER | No | — | FK | `participant_studies.id` (`CASCADE`) | Participant study enrollment reference. |
| `custom_variable_id`| INTEGER | No | — | FK | `study_custom_variables.id` (`CASCADE`) | Study custom variable reference. |
| `response_id` | INTEGER | Yes | `NULL` | FK | `responses.id` (`SET NULL`) | Source survey response if populated by survey. |
| `value` | TEXT | No | `''` | — | — | Stored variable value. |
| `updated_at` | TIMESTAMPTZ | No | `now()` | — | — | Last updated timestamp. |

- **Unique Constraint**: `uq_part_var_study_variable` (`participant_study_id`, `custom_variable_id`).

---

### 3.4 Table: `participant_contacts`
- **Purpose**: Operational contact history logging (FUNC-057).
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `participant_study_id`| INTEGER | No | — | FK | `participant_studies.id` (`CASCADE`) | Participant enrollment reference. |
| `contacted_by_user_id`| INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | Staff member who performed contact. |
| `contact_type` | VARCHAR(50) | No | `'Phone Call'` | — | — | Contact category (Phone Call, Email, In-Person). |
| `contact_datetime` | TIMESTAMPTZ | No | `now()` | — | — | Date/time of contact. |
| `method` | VARCHAR(50) | Yes | `NULL` | — | — | Method (Phone, In-Person, SMS). |
| `spoke_to` | VARCHAR(100) | Yes | `NULL` | — | — | Person spoken with. |
| `regarding` | VARCHAR(255) | Yes | `NULL` | — | — | Contact subject / topic. |
| `outcome` | VARCHAR(100) | Yes | `NULL` | — | — | Contact outcome result. |
| `comments` | TEXT | No | `''` | — | — | Detailed staff notes. |
| `status` | VARCHAR(50) | No | `'COMPLETED'` | — | — | Status of contact. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Log created timestamp. |

---

### 3.5 Table: `participant_events`
- **Purpose**: Scheduled appointments and clinical visits for enrolled participants.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `participant_study_id`| INTEGER | No | — | FK | `participant_studies.id` (`CASCADE`) | Participant study enrollment. |
| `study_event_id` | INTEGER | No | — | FK | `study_events.id` (`CASCADE`) | Scheduled event type. |
| `scheduled_at` | TIMESTAMPTZ | No | — | — | Indexed | Appointment date and time. |
| `status` | VARCHAR(30) | No | `'SCHEDULED'` | — | — | Status (`SCHEDULED`, `COMPLETED`, `MISSED`, `CANCELLED`). |
| `completed_at` | TIMESTAMPTZ | Yes | `NULL` | — | — | Actual completion timestamp. |

---

### 3.6 Table: `tasks`
- **Purpose**: Work items assigned to staff for participants or events.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Study reference. |
| `participant_study_id`| INTEGER | Yes | `NULL` | FK | `participant_studies.id` (`CASCADE`) | Associated participant enrollment. |
| `assigned_to_user_id`| INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | Staff assignee. |
| `title` | VARCHAR(255) | No | — | — | — | Task title. |
| `status` | VARCHAR(30) | No | `'PENDING'` | — | Indexed | Status (`PENDING`, `IN_PROGRESS`, `COMPLETED`, `CANCELLED`). |
| `due_date` | DATE | Yes | `NULL` | — | — | Due date. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Created timestamp. |

---

### 3.7 Table: `communication_logs`
- **Purpose**: Outbound communication history and delivery audit trail.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | No | — | FK | `studies.id` (`CASCADE`) | Study reference. |
| `participant_id` | INTEGER | No | — | FK | `participants.id` (`RESTRICT`) | Recipient participant. |
| `template_id` | INTEGER | Yes | `NULL` | FK | `communication_templates.id` (`SET NULL`) | Template used. |
| `recipient_address`| VARCHAR(255) | No | — | — | — | Snapshot of destination email/phone at send time. |
| `channel` | VARCHAR(20) | No | `'EMAIL'` | — | — | Delivery channel. |
| `status` | VARCHAR(30) | No | `'SENT'` | — | — | Status (`SENT`, `DELIVERED`, `FAILED`). |
| `sent_at` | TIMESTAMPTZ | No | `now()` | — | Indexed | Delivery timestamp. |

---

### 3.8 Table: `documents`
- **Purpose**: Metadata for uploaded and generated PDF consent forms and study documents.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `file_name` | VARCHAR(255) | No | — | — | — | Original file name. |
| `storage_key` | VARCHAR(255) | No | — | — | UNIQUE | Secure object storage path / key. |
| `content_type` | VARCHAR(100) | No | — | — | — | MIME content type (e.g. `application/pdf`). |
| `file_size_bytes` | BIGINT | No | — | — | — | File size in bytes. |
| `checksum_sha256` | VARCHAR(64) | Yes | `NULL` | — | — | SHA-256 cryptographic checksum. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Uploaded timestamp. |

---

### 3.9 Table: `participant_consents`
- **Purpose**: eConsent signature records, timestamps, and investigator countersignatures.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `participant_study_id`| INTEGER | No | — | FK | `participant_studies.id` (`RESTRICT`) | Participant enrollment reference. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`RESTRICT`) | eConsent survey instrument. |
| `signature_data` | TEXT | No | — | — | — | Signature data string / image snapshot. |
| `signed_at` | TIMESTAMPTZ | No | `now()` | — | — | Patient signature timestamp. |
| `counter_signed_by_user_id`| INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | Investigator staff user countersigning. |
| `counter_signed_at`| TIMESTAMPTZ | Yes | `NULL` | — | — | Counter-signature timestamp. |
| `pdf_document_id` | INTEGER | Yes | `NULL` | FK | `documents.id` (`SET NULL`) | Generated signed PDF document reference. |

---

## 4. Domain: Surveys, Questions & Logic Engine

### 4.1 Table: `surveys`
- **Purpose**: Survey definitions, authoring configuration, and EnrollNow study intake settings.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | Yes | `NULL` | FK | `studies.id` (`SET NULL`) | Owning study (nullable for legacy surveys). |
| `title` | VARCHAR(255) | No | — | — | — | Survey display title. |
| `description` | TEXT | No | `''` | — | — | Survey description / instructions. |
| `status` | VARCHAR(30) | No | `'DRAFT'` | — | Indexed | Lifecycle status (`DRAFT`, `PUBLISHED`, `ARCHIVED`). |
| `anonymous_responses`| BOOLEAN | No | `true` | — | — | Anonymous response indicator. |
| `allow_multiple_responses`| BOOLEAN | No | `false` | — | — | Allow multiple submissions flag. |
| `show_progress_bar` | BOOLEAN | No | `true` | — | — | Show progress bar flag. |
| `thank_you_message` | TEXT | No | `'Thank you for your valuable feedback!'` | — | — | Post-submit thank-you message. |
| `is_global_submission`| BOOLEAN | No | `false` | — | — | Submissions marked as global registry entries. |
| `trigger_email_notification`| BOOLEAN | No | `false` | — | — | Auto-trigger notification email on submission. |
| `enable_econsent_countersign`| BOOLEAN | No | `false` | — | — | Require investigator counter-signature. |
| `require_recaptcha` | BOOLEAN | No | `false` | — | — | Require reCAPTCHA verification for external URLs. |
| `public_token` | VARCHAR(64) | No | — | — | UNIQUE, Indexed | Unique public submission token. |
| `definition_json` | TEXT | No | `'{}'` | — | — | SurveyJS Creator V2 JSON form definition. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | — | Creation timestamp. |
| `updated_at` | TIMESTAMPTZ | No | `now()` | — | — | Last updated timestamp. |

---

### 4.2 Table: `survey_versions`
- **Purpose**: Immutable published survey versions preserving exact form schemas.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`CASCADE`) | Parent survey. |
| `version_number` | INTEGER | No | `1` | — | — | Monotonically increasing version number. |
| `definition_json` | TEXT | No | `'{}'` | — | — | Immutable JSON snapshot of survey definition. |
| `status` | VARCHAR(30) | No | `'PUBLISHED'` | — | — | Version status (`PUBLISHED`, `SUPERSEDED`). |
| `published_at` | TIMESTAMPTZ | No | `now()` | — | — | Published timestamp. |
| `published_by_user_id`| INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | Publishing staff user. |

- **Unique Constraint**: `uq_survey_versions_survey_version` (`survey_id`, `version_number`).

---

### 4.3 Table: `survey_sections`
- **Purpose**: Multi-page or titled section groupings.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`CASCADE`) | Owning survey. |
| `title` | VARCHAR(255) | No | — | — | — | Section title. |
| `description` | TEXT | No | `''` | — | — | Section instructions. |
| `position` | INTEGER | No | `0` | — | — | Display position index. |

---

### 4.4 Table: `questions`
- **Purpose**: Normalized question definitions linked to study custom variables.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`CASCADE`) | Parent survey. |
| `custom_variable_id`| INTEGER | Yes | `NULL` | FK | `study_custom_variables.id` (`SET NULL`) | Linked custom variable. |
| `position` | INTEGER | No | `0` | — | — | Question sequence index. |
| `type` | VARCHAR(50) | No | — | — | — | Question type (e.g., `Single Choice`, `Yes / No`, `Rating`, `Signature`). |
| `text` | TEXT | No | — | — | — | Question text / label. |
| `required` | BOOLEAN | No | `false` | — | — | Mandatory question flag. |
| `options_json` | TEXT | No | `'[]'` | — | — | JSON list of choices (retained for backward compatibility). |

---

### 4.5 Table: `question_options`
- **Purpose**: Normalized choice values for select, dropdown, and checkbox questions.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `question_id` | INTEGER | No | — | FK | `questions.id` (`CASCADE`) | Parent question. |
| `label` | VARCHAR(255) | No | — | — | — | Display option text. |
| `value` | VARCHAR(255) | No | — | — | — | Underlying submitted value. |
| `position` | INTEGER | No | `0` | — | — | Choice sequence order. |

---

### 4.6 Table: `logic_rules`
- **Purpose**: Branching conditions and participant status inclusion logic.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`CASCADE`) | Owning survey. |
| `if_question_id` | INTEGER | No | — | FK | `questions.id` (`CASCADE`) | Condition source question. |
| `condition` | VARCHAR(30) | No | `'is'` | — | — | Comparison operator (`is`, `is not`, `greater_than`, `contains`). |
| `value` | VARCHAR(255) | No | — | — | — | Target match value. |
| `then_action` | VARCHAR(30) | No | `'SHOW_QUESTION'`| — | — | Action (`SHOW_QUESTION`, `HIDE_QUESTION`, `SET_STATUS`). |
| `then_question_id` | INTEGER | Yes | `NULL` | FK | `questions.id` (`CASCADE`) | Target question for branching action. |
| `then_status_id` | INTEGER | Yes | `NULL` | FK | `participant_statuses.id` (`SET NULL`) | Target recruitment status for `SET_STATUS` action. |

---

## 5. Domain: Responses & Submissions

### 5.1 Table: `responses`
- **Purpose**: Intake submission sessions linking answers to study participants.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`CASCADE`) | Survey reference. |
| `survey_version_id`| INTEGER | Yes | `NULL` | FK | `survey_versions.id` (`SET NULL`) | Exact frozen survey version. |
| `study_id` | INTEGER | Yes | `NULL` | FK | `studies.id` (`SET NULL`) | Study reference. |
| `participant_id` | INTEGER | Yes | `NULL` | FK | `participants.id` (`SET NULL`) | Subject registry reference. |
| `participant_study_id`| INTEGER | Yes | `NULL` | FK | `participant_studies.id` (`SET NULL`) | Study enrollment record. |
| `submission_type` | VARCHAR(30) | No | `'EXTERNAL'` | — | Check in (`'INTERNAL'`, `'EXTERNAL'`) | Internal staff screening vs external public web submit. |
| `status` | VARCHAR(30) | No | `'COMPLETED'` | — | Indexed | Submission status (`COMPLETED`, `IN_PROGRESS`). |
| `session_token` | VARCHAR(128) | Yes | `NULL` | — | Indexed | Anonymous session / duplicate prevention token. |
| `user_id` | INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | Staff user who submitted (if internal). |
| `started_at` | TIMESTAMPTZ | No | `now()` | — | — | Start timestamp. |
| `completed_at` | TIMESTAMPTZ | Yes | `NULL` | — | — | Completion timestamp. |

---

### 5.2 Table: `response_answers`
- **Purpose**: Individual answers to specific questions in a submission.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `response_id` | INTEGER | No | — | FK | `responses.id` (`CASCADE`) | Parent response session. |
| `question_id` | INTEGER | No | — | FK | `questions.id` (`CASCADE`) | Answered question. |
| `value` | TEXT | No | `''` | — | — | Submitted value (JSON/Text). |

---

### 5.3 Table: `survey_assignments`
- **Purpose**: Direct assignment of surveys to respondents.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `user_id` | INTEGER | No | — | FK | `users.id` (`CASCADE`) | Target user. |
| `survey_id` | INTEGER | No | — | FK | `surveys.id` (`CASCADE`) | Target survey. |
| `assigned_at` | TIMESTAMPTZ | No | `now()` | — | — | Assignment timestamp. |

- **Unique Constraint**: `uq_survey_assignments_user_survey` (`user_id`, `survey_id`).

---

## 6. Domain: Enterprise Audit Logging

### 6.1 Table: `audit_logs`
- **Purpose**: Centralized, HIPAA-compliant audit trail recording all clinical data mutations.
- **Primary Key**: `id` (INTEGER, auto-increment)

| Column | Type | Nullable | Default | PK/FK | Constraints | Description |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `id` | INTEGER | No | `nextval` | PK | Primary Key | Technical identifier. |
| `study_id` | INTEGER | Yes | `NULL` | FK | `studies.id` (`SET NULL`) | Study context (if study-scoped). |
| `survey_id` | INTEGER | Yes | `NULL` | FK | `surveys.id` (`SET NULL`) | Survey reference (retained for backward compatibility). |
| `actor_user_id` | INTEGER | Yes | `NULL` | FK | `users.id` (`SET NULL`) | System user who performed the action. |
| `action` | VARCHAR(100) | No | — | — | Indexed | Action name (e.g. `STUDY_CREATED`, `STATUS_CHANGED`, `CONSENT_SIGNED`). |
| `entity_type` | VARCHAR(50) | No | `'SURVEY'` | — | Indexed | Target entity type (`STUDY`, `PARTICIPANT`, `SURVEY`, `RESPONSE`, `CONSENT`). |
| `entity_id` | INTEGER | Yes | `NULL` | — | Indexed | Target entity technical ID. |
| `correlation_id` | VARCHAR(64) | Yes | `NULL` | — | Indexed | Request correlation ID (`X-Request-ID`). |
| `ip_address` | VARCHAR(45) | Yes | `NULL` | — | — | Client IPv4 / IPv6 address. |
| `details_json` | TEXT | No | `'{}'` | — | — | JSON before/after state diff. |
| `created_at` | TIMESTAMPTZ | No | `now()` | — | Indexed | Audit event timestamp. |
