# Database Normalization Decisions & Design Rationale

## 1. Normalization Level

The EnrollNow database architecture targets **Third Normal Form (3NF)** for all transactional, relational, and configuration data.

### Principles Applied
1. **1NF (Atomic Attributes)**: Every column stores atomic values. Relational choices and multi-valued options are normalized into child tables (`question_options`).
2. **2NF (Full Functional Dependency)**: All non-key attributes in junction tables (`participant_studies`, `study_users`, `study_sites`, `participant_variable_values`) depend on the full composite/surrogate primary key.
3. **3NF (No Transitive Dependencies)**: Attributes belonging to related entities (such as user names, organization names, study titles, and site names) are NOT duplicated into child records. Instead, stable surrogate integer foreign keys (`user_id`, `study_id`, `organization_id`, `site_id`, `participant_id`) are stored.

---

## 2. Mandatory "No Duplicate Person Data" Enforcement

A common anti-pattern in clinical software is copying human subject names, emails, and staff names into responses, appointments, tasks, and audit records.

### Anti-Pattern vs Normalized Target

| Anti-Pattern (Violates 3NF / Creates Inconsistencies) | Target Normalized Design (3NF) | Rationale |
| :--- | :--- | :--- |
| `responses.participant_name`, `responses.participant_email` | `responses.participant_id -> participants.id` | Single source of truth for participant PII. When a participant updates their name or email in the registry, all historical response links remain valid without data corruption. |
| `tasks.assigned_user_name` | `tasks.assigned_to_user_id -> users.id` | Allows staff re-assignment, role changes, and proper foreign key integrity. |
| `participant_studies.study_name` | `participant_studies.study_id -> studies.id` | Study title changes do not require cascading updates to thousands of enrollment records. |
| `audit_logs.actor_email`, `audit_logs.actor_name` | `audit_logs.actor_user_id -> users.id` | Actor foreign key points to exact user account. |

---

## 3. Intentional Historical Snapshots (Documented Denormalization)

Normalization must not destroy auditability or historical non-repudiation in clinical trials. The following intentional snapshots are explicitly documented and isolated from transactional fields:

1. **`communication_logs.recipient_address`**:
   - *Nature*: Snapshot string (e.g. `jane.doe@example.com` or `+1-555-0199`).
   - *Reason*: If a participant changes their email address next month, the audit log must preserve the *exact address to which the communication was sent* at the time of delivery for regulatory verification.
2. **`participant_consents.signature_data`**:
   - *Nature*: Immutable vector / image data string.
   - *Reason*: 21 CFR Part 11 and GCP compliance require preserving the exact cryptographic/visual signature captured at the time the participant consented.
3. **`survey_versions.definition_json`**:
   - *Nature*: Immutable serialized JSON snapshot of the survey schema.
   - *Reason*: If an active survey is modified in the builder (e.g., questions added or rephrased), responses collected under version 1 must remain linked to the frozen version 1 definition.
4. **`audit_logs.details_json`**:
   - *Nature*: Immutable JSON before/after state diff.
   - *Reason*: Preserves exact state transitions for security compliance.

---

## 4. Relational Columns vs JSON / JSONB Decisions

| Entity & Field | Format | Technical & Business Justification |
| :--- | :---: | :--- |
| `questions.text`, `questions.type`, `questions.required`, `questions.position` | **Relational Columns** | Need direct querying, filtering, ordering, and constraints across API endpoints and reporting queries. |
| `question_options.label`, `question_options.value` | **Relational Table** | Normalized choice entities allow relational integrity and option-level analytics. |
| `questions.options_json` | **Text / JSON** | Retained for 100% backward compatibility with legacy Survey Builder clients while new models populate relational options. |
| `surveys.definition_json` | **Text / JSONB** | SurveyJS Creator V2 uses rich, dynamic JSON schemas (themes, dynamic matrices, panels, expressions). Normalizing every SurveyJS rendering property into dozens of tiny tables would create extreme complexity without query benefits. Storing the complete definition as JSON alongside normalized questions provides the optimal hybrid architecture. |
| `study_custom_variables.options_json` | **Text / JSON** | Lightweight choice list for single/multi-select custom study variables. |
| `audit_logs.details_json` | **Text / JSONB** | Flexible schema-less payload capturing arbitrary entity attribute deltas. |
