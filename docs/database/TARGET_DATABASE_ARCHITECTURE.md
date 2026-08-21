# Target Database Architecture & Domain Model

## 1. Architectural Vision: Clinical Participant Operations Platform

The EnrollNow database architecture transitions the application from a standalone generic survey tool to a **HIPAA-compliant, SOC 2–ready participant operations and recruitment platform**.

Surveys in EnrollNow serve as **intake and screening instruments** that feed directly into a clinical recruitment pipeline. 

```
                               ┌──────────────────────────┐
                               │   ORGANIZATIONS & SITES  │
                               └────────────┬─────────────┘
                                            │
                               ┌────────────▼─────────────┐
                               │         STUDIES          │
                               └────────────┬─────────────┘
                                            │
                 ┌──────────────────────────┼──────────────────────────┐
                 │                          │                          │
   ┌─────────────▼────────────┐┌────────────▼─────────────┐┌───────────▼──────────┐
   │  STUDY CONFIGURATION     ││   RECRUITMENT FUNNEL     ││   SURVEYS & INTAKE   │
   │  • Statuses              ││   • Participants         ││   • Surveys & Versions│
   │  • Custom Variables      ││   • Study Enrollments    ││   • Questions & Opts │
   │  • Events & Bulk Tasks   ││   • Variable Values      ││   • Inclusion Logic  │
   │  • Comms Templates       ││   • Events & Tasks       ││   • Responses & Ans  │
   └──────────────────────────┘└──────────────────────────┘└──────────────────────┘
                                            │
                               ┌────────────▼─────────────┐
                               │   GOVERNANCE & AUDIT     │
                               │   • Users & Scoped Roles │
                               │   • eConsent & Signatures│
                               │   • Enterprise Audit Log │
                               └──────────────────────────┘
```

---

## 2. Bounded Contexts & Core Entities

### 2.1 Governance & Multi-Tenancy Domain
1. **`organizations`**: Represents research institutions or enterprise sponsor organizations.
2. **`sites`**: Clinical research trial sites/locations under an organization.
3. **`users`**: System users (Site Admins, Site Managers, Study Coordinators, Investigators, Staff).
4. **`study_users`**: Scoped user access and permissions per study.

### 2.2 Study Configuration Domain
5. **`studies`**: Clinical research studies/protocols with IRB details, recruitment targets (N), and dates.
6. **`study_sites`**: Many-to-many junction linking studies to participating clinical sites.
7. **`participant_statuses`**: Study-specific recruitment pipeline statuses grouped into stages (`POTENTIAL` vs `ENROLLED`).
8. **`study_custom_variables`**: Dynamic data dictionary variables (e.g. `Smoker`, `Diabetes_`) linking survey answers to participant profiles.

### 2.3 Participant & Recruitment Pipeline Domain
9. **`participants`**: Global participant registry (`/registry`) holding deduplicated master demographic and contact details.
10. **`participant_studies`**: Participant enrollment in a specific study, tracking recruitment source, pipeline status, and enrollment stage.
11. **`participant_variable_values`**: Evaluated custom variable values populated from survey submissions or staff entry.

### 2.4 Survey & Intake Domain
12. **`surveys`**: Extended survey entity scoped to a `study_id`, containing EnrollNow flags (eConsent, reCAPTCHA, global submission, email notification).
13. **`survey_versions`**: Immutable version snapshots created when surveys are published.
14. **`survey_sections`**: Pagination and page groupings.
15. **`questions`**: Normalized question definitions linked to `study_custom_variables`.
16. **`question_options`**: Normalized choices for single/multi-choice, dropdown, and matrix questions.
17. **`logic_rules`**: Branching rules and status-setting inclusion criteria (`SET_STATUS` -> `Screen Pass` / `Screen Fail`).
18. **`survey_assignments`**: Administrative assignment of surveys to users/respondents.

### 2.5 Response & Submission Domain
19. **`responses`**: Survey submission sessions capturing `submission_type` (`INTERNAL` vs `EXTERNAL`), `participant_id`, `study_id`, and `survey_version_id`.
20. **`response_answers`**: Normalized question answer values.

### 2.6 Operations, Scheduling & Consent Domain
21. **`study_events`**: Study visit definitions (Intake, Screening Call, Consent Visit).
22. **`participant_events`**: Scheduled and completed participant calendar events.
23. **`tasks`**: Staff work items and bulk task group executions.
24. **`communication_templates`**: Email and SMS templates with placeholder substitution.
25. **`communication_logs`**: Historical message delivery log with immutable recipient address snapshots.
26. **`participant_consents`**: eConsent signature records, timestamps, and countersignatures.
27. **`documents`**: Metadata for uploaded and generated PDF consent forms / files.

### 2.7 Enterprise Audit Domain
28. **`audit_logs`**: Centralized, HIPAA-compliant audit trail recording all clinical data and workflow mutations with correlation IDs.

---

## 3. Practical Normalization & Relational Standards

### 3.1 Third Normal Form (3NF) Compliance
- Every non-key attribute depends solely on the primary key (no transitive dependencies).
- Foreign keys (`user_id`, `participant_id`, `study_id`, `organization_id`, `site_id`, `survey_id`) are used instead of copying names or descriptive titles.

### 3.2 No Duplicate Person Data Rule
- **Staff/System Users**: Stored in `users`. Transactional records store `user_id` (or `actor_user_id`, `created_by_user_id`, `assigned_to_user_id`).
- **Clinical Trial Subjects**: Stored in `participants`. Transactional records store `participant_id` (or `participant_study_id`).
- Under no circumstances are names (`first_name`, `last_name`), emails, or phone numbers duplicated into responses, tasks, events, or assignments.

### 3.3 Intentional Historical Snapshots
- **`communication_logs.recipient_address`**: Preserves the exact email/phone number destination used at the time of transmission for non-repudiation.
- **`participant_consents.signature_data`**: Preserves immutable signature vector / image representation at the exact moment of signing.
- **`survey_versions.definition_json`**: Preserves the exact frozen survey form definition when a version is published.
- **`audit_logs.details_json`**: Captures change deltas and before/after state snapshots.

---

## 4. Key Strategy & Naming Conventions

1. **Primary Keys**: Consistent auto-incrementing integer identifiers (`id`) backed by PostgreSQL sequences.
2. **Business Identifiers**: Explicit unique columns (e.g. `studies.short_name`, `participants.email`, `surveys.public_token`, `participant_studies.study_participant_id`).
3. **Foreign Keys**: Explicit `ON DELETE` rules:
   - Strong composition / child records: `CASCADE` (e.g., `questions -> surveys`, `question_options -> questions`, `response_answers -> responses`).
   - Essential business and audit references: `RESTRICT` (e.g., `participant_studies -> studies`, `participant_studies -> participants`, `audit_logs -> users`).
   - Non-critical references: `SET NULL` (e.g., `responses.user_id`, `surveys.study_id`).
4. **Naming Standard**: Strict `snake_case` naming for all tables, columns, constraints, and indexes. Plural table names used consistently.
5. **Timestamps**: All timestamps use `TIMESTAMP WITH TIME ZONE` (`TIMESTAMPTZ`) defaulting to `now()`.
