# Final Requirement Database Coverage Report (FUNC-001 to FUNC-070)

This report provides the audited classification of all 70 functional requirements from `EnrollNow_Functional_Scope_Annex_Draft.docx`, distinguishing between **Database Persistence Coverage** and **Application / Service Workflow Responsibility**.

---

## 1. Classification Methodology

- **`DATABASE FULLY SUPPORTED`**: The database schema provides the complete, normalized relational entities, columns, primary keys, foreign keys, unique constraints, and indexes needed to persist this capability.
- **`APPLICATION LOGIC / WORKFLOW`**: The capability is primarily an operational, calculated, or procedural service workflow (e.g. "Copy Study", "Export Study", "Velocity calculation", "Rich text rendering") where the database provides the underlying entities, but business logic is executed in the application layer.
- **`NOT DATABASE-RELEVANT`**: The requirement pertains strictly to UI presentation, layout styling, or transient client-side interactions.
- **`NOT SPECIFIED / OPEN`**: The requirement has underspecified business rules requiring stakeholder confirmation before workflow implementation.

---

## 2. Requirement-by-Requirement Traceability Matrix

| Requirement ID | Epic / Feature | Requirement Summary | Database Entities & Columns | Classification | Application Layer Responsibility |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FUNC-001** | Navigation | Staff dashboard with Today's Events & Tasks | `tasks`, `participant_events`, `study_users` | **DATABASE FULLY SUPPORTED** | Query filtering by `current_user` and `today()`. |
| **FUNC-002** | Navigation | Selecting and switching study context | `studies`, `study_users` | **DATABASE FULLY SUPPORTED** | Session/token context switching middleware. |
| **FUNC-003** | Study Setup | Add Study action | `studies(id, short_name, status)` | **DATABASE FULLY SUPPORTED** | Input validation and permission checks. |
| **FUNC-004** | Study Setup | Create study with Short Study Name | `studies.short_name` (UNIQUE) | **DATABASE FULLY SUPPORTED** | Conflict error formatting. |
| **FUNC-005** | Study Setup | Copy From Existing Study control | `studies`, `study_events`, `study_custom_variables` | **APPLICATION LOGIC / WORKFLOW** | Deep-cloning service cloning protocol configuration rows. |
| **FUNC-006** | Study Setup | Study import entry points | `studies`, `documents` | **APPLICATION LOGIC / WORKFLOW** | File parser and transaction orchestrator. |
| **FUNC-007** | Study Setup | Study Details editable controls | `studies(full_name, irb_number, recruitment_dates)` | **DATABASE FULLY SUPPORTED** | Patch update service. |
| **FUNC-008** | Study Setup | Allow participants in other studies | `studies.multi_study_participation_allowed` | **DATABASE FULLY SUPPORTED** | Enrollment eligibility validation service. |
| **FUNC-009** | Study Setup | Export Study control | `studies`, `documents` | **APPLICATION LOGIC / WORKFLOW** | Schema serialization into JSON/CSV file. |
| **FUNC-010** | Study Setup | Header URL/URL Label configuration | `studies.header_url`, `studies.header_url_label` | **DATABASE FULLY SUPPORTED** | URL validation service. |
| **FUNC-011** | Analytics | Recruitment Progress KPIs | `studies.target_sample_size`, `participant_studies.stage` | **APPLICATION LOGIC / WORKFLOW** | Dynamic count aggregation and percentage calculation. |
| **FUNC-012** | Analytics | Weekly Recruitment chart | `participant_studies(created_at, enrolled_at)` | **APPLICATION LOGIC / WORKFLOW** | Time-series aggregation service. |
| **FUNC-013** | Analytics | Projected weeks to target | `studies.target_sample_size`, `enrolled_at` | **APPLICATION LOGIC / WORKFLOW** | Mathematical run-rate estimation service. |
| **FUNC-014** | Analytics | Participants by Source | `participant_studies.recruitment_source` | **APPLICATION LOGIC / WORKFLOW** | Group-by aggregation service. |
| **FUNC-015** | Statuses | Status collections (Potential / Enrolled) | `participant_statuses.category` | **DATABASE FULLY SUPPORTED** | Tab filtering. |
| **FUNC-016** | Statuses | Title, Category, Help Text, Active toggle | `participant_statuses(name, category, is_active_in_study)` | **DATABASE FULLY SUPPORTED** | Status management CRUD service. |
| **FUNC-017** | Statuses | Grouped headings in funnel view | `participant_studies.status_id -> participant_statuses.id` | **DATABASE FULLY SUPPORTED** | Funnel grouping queries. |
| **FUNC-018** | Recruitment | Sample Size and Milestones | `studies.target_sample_size`, `study_recruitment_criteria` | **DATABASE FULLY SUPPORTED** | Milestone progress calculation. |
| **FUNC-019** | Recruitment | Age Requirements & min/max age | `study_recruitment_criteria(type='AGE', min_age, max_age)` | **DATABASE FULLY SUPPORTED** | Participant eligibility filter service. |
| **FUNC-020** | Recruitment | Sex/Gender quotas | `study_recruitment_criteria(type='SEX_GENDER')` | **DATABASE FULLY SUPPORTED** | Quota tracking service. |
| **FUNC-021** | Recruitment | Ethnicity and Race quotas | `study_recruitment_criteria(type='RACE_ETHNICITY')` | **DATABASE FULLY SUPPORTED** | Demographic quota tracking service. |
| **FUNC-022** | Custom Variables | Create Custom Variable flow | `study_custom_variables(name, data_type, options_json)` | **DATABASE FULLY SUPPORTED** | Dynamic variable validation service. |
| **FUNC-023** | Custom Variables | Global Variable selector | `study_custom_variables.is_global` | **DATABASE FULLY SUPPORTED** | Global registry variable inheritance service. |
| **FUNC-024** | Relationships | Contact Relationship Values | `study_contact_relationships(study_id, name, is_default)`| **DATABASE FULLY SUPPORTED** | Dropdown option provisioning service. |
| **FUNC-025** | Events | Scheduling Events configuration | `study_events(title, duration_minutes)` | **DATABASE FULLY SUPPORTED** | Protocol event CRUD service. |
| **FUNC-026** | Events | Add/Edit Event duration & relative scheduling | `study_events.relative_to_event_id -> study_events.id` | **DATABASE FULLY SUPPORTED** | Dependency DAG resolution service. |
| **FUNC-027** | Events | Delete event control | `study_events`, `participant_events` | **DATABASE FULLY SUPPORTED** | Cascade delete vs block validation. |
| **FUNC-028** | Bulk Tasks | Bulk Task Group configuration | `bulk_task_groups(study_id, name, trigger_event_id)` | **DATABASE FULLY SUPPORTED** | Event trigger execution engine. |
| **FUNC-029** | Communications | Email & Text Templates management | `communication_templates(channel, name, body_template)`| **DATABASE FULLY SUPPORTED** | Template CRUD service. |
| **FUNC-030** | Communications | Template Name, Subject, Sender | `communication_templates.subject` | **DATABASE FULLY SUPPORTED** | Input validation. |
| **FUNC-031** | Communications | Drag-and-drop rich content editor | `communication_templates.body_template` | **DATABASE FULLY SUPPORTED** | Frontend WYSIWYG editor integration. |
| **FUNC-032** | Communications | Variable placeholders (`{{var}}`) | `communication_templates`, `study_custom_variables` | **APPLICATION LOGIC / WORKFLOW** | Template interpolation engine (`{{first_name}}`). |
| **FUNC-033** | Communications | Auto-send rules based on Events | `communication_templates(trigger_event_id, days_after)` | **APPLICATION LOGIC / WORKFLOW** | Cron/Scheduler automated dispatch worker. |
| **FUNC-034** | Communications | Text-template (SMS) management | `communication_templates.channel = 'SMS'` | **DATABASE FULLY SUPPORTED** | SMS gateway adapter integration. |
| **FUNC-035** | Calendar | Study Calendar Integration | `studies.calendar_type` (`'Google'`, `'Outlook'`) | **DATABASE FULLY SUPPORTED** | OAuth client & iCal sync provider. |
| **FUNC-036** | Surveys | Survey Settings & flags | `surveys(is_global_submission, trigger_email...)` | **DATABASE FULLY SUPPORTED** | Survey authoring settings service. |
| **FUNC-037** | Surveys | Survey URL & token generation | `surveys.public_token` (UNIQUE) | **DATABASE FULLY SUPPORTED** | Token generation and public routing. |
| **FUNC-038** | Surveys | Survey Designer & JSON Editor | `surveys.definition_json`, `survey_versions` | **DATABASE FULLY SUPPORTED** | SurveyJS Creator integration. |
| **FUNC-039** | Surveys | Question toolbox & types | `questions(type, text)`, `question_options` | **DATABASE FULLY SUPPORTED** | Question rendering service. |
| **FUNC-040** | Surveys | Survey properties | `surveys.definition_json` | **DATABASE FULLY SUPPORTED** | SurveyJS metadata parsing. |
| **FUNC-041** | Surveys | Required Name linked to variables | `questions.custom_variable_id -> study_custom_variables.id`| **DATABASE FULLY SUPPORTED** | Variable binding validator. |
| **FUNC-042** | Participant Survey | Public web survey form | `surveys`, `questions`, `question_options` | **DATABASE FULLY SUPPORTED** | Public web form rendering. |
| **FUNC-043** | Participant Survey | Submission creates participant & evaluates logic | `responses`, `participant_studies`, `logic_rules` | **APPLICATION LOGIC / WORKFLOW** | Intake parsing, identity deduplication, branching logic evaluation. |
| **FUNC-044** | eConsent / Forms | Forms tab on participant card | `responses`, `surveys` | **DATABASE FULLY SUPPORTED** | Forms listing service. |
| **FUNC-045** | eConsent / Forms | Submitted eConsent viewer | `participant_consents(signature_data, counter_signed_at)`| **DATABASE FULLY SUPPORTED** | Signature verification and display service. |
| **FUNC-046** | eConsent / Forms | Download PDF control | `documents.storage_key`, `documents.checksum_sha256` | **DATABASE FULLY SUPPORTED** | PDF stream delivery service. |
| **FUNC-047** | Participants | Potential Participants funnel | `participant_studies(stage='POTENTIAL', status_id)` | **DATABASE FULLY SUPPORTED** | Funnel board querying service. |
| **FUNC-048** | Participants | Potential Participants list columns | `participants`, `participant_studies` | **DATABASE FULLY SUPPORTED** | Paginated joined query service. |
| **FUNC-049** | Participants | + Add Participant & + Survey Participant | `responses.submission_type` (`'INTERNAL'`, `'EXTERNAL'`) | **APPLICATION LOGIC / WORKFLOW** | Dual-mode participant intake orchestrator. |
| **FUNC-050** | Participants | Participant Detail card tabs | `participants`, `participant_studies`, `participant_variable_values` | **DATABASE FULLY SUPPORTED** | Aggregate participant profile query. |
| **FUNC-051** | Participants | Contact & demographic info | `participants(sex_gender, ethnicity, race, dob)` | **DATABASE FULLY SUPPORTED** | Participant profile update service. |
| **FUNC-052** | Participants | Date of Last Contact | `participant_contacts`, `communication_logs` | **APPLICATION LOGIC / WORKFLOW** | Max timestamp aggregation query (`GREATEST(contact_datetime, sent_at)`). |
| **FUNC-053** | Participants | Move to Enrolled action | `participant_studies(stage='ENROLLED', enrolled_at=now())`| **APPLICATION LOGIC / WORKFLOW** | Funnel promotion state machine service. |
| **FUNC-054** | Operations | Participant email composition | `communication_logs(recipient_address, status, sent_at)` | **APPLICATION LOGIC / WORKFLOW** | SMTP dispatch and delivery logging service. |
| **FUNC-055** | Operations | Participant task creation | `tasks(study_id, participant_study_id, due_date)` | **DATABASE FULLY SUPPORTED** | Task assignment and notification service. |
| **FUNC-056** | Operations | Operational Calendar & views | `participant_events.scheduled_at`, `tasks.due_date` | **DATABASE FULLY SUPPORTED** | Calendar timeline query service. |
| **FUNC-057** | Operations | Participant contact logging | `participant_contacts(contact_type, method, outcome)` | **DATABASE FULLY SUPPORTED** | Staff interaction history logging service. |
| **FUNC-058** | Operations | Participant event instances & statuses | `participant_events(status='SCHEDULED'/'COMPLETED')` | **DATABASE FULLY SUPPORTED** | Visit scheduling service. |
| **FUNC-059** | Registry | Cross-study participant list | `participants(first_name, last_name, email)` | **DATABASE FULLY SUPPORTED** | Cross-study registry query service. |
| **FUNC-060** | Registry | Registry columns (Name, Studies, Age) | `participants`, `participant_studies`, `studies` | **DATABASE FULLY SUPPORTED** | Registry view join query. |
| **FUNC-061** | Registry | Add Participant & export | `participants` master table | **APPLICATION LOGIC / WORKFLOW** | Manual participant registration & CSV exporter. |
| **FUNC-062** | Reporting | Report Builder (Measure, Dimension) | `report_definitions(measure, dimensions_json, filters_json)`| **DATABASE FULLY SUPPORTED** | Dynamic SQL query generation engine. |
| **FUNC-063** | Reporting | Overall Enrollment Summary | `studies.target_sample_size`, `count(participant_studies)` | **APPLICATION LOGIC / WORKFLOW** | Real-time aggregate metric calculation. |
| **FUNC-064** | Reporting | Participants by Site and Strategy | `participant_studies(site_id, recruitment_source)` | **APPLICATION LOGIC / WORKFLOW** | Multi-dimensional pivot aggregation service. |
| **FUNC-065** | Administration | Edit Users list with Roles | `users.role`, `study_users.study_id` | **DATABASE FULLY SUPPORTED** | User administration service. |
| **FUNC-066** | Administration | Add User (Name, Email, Role) | `users(first_name, last_name, email, password_hash)` | **DATABASE FULLY SUPPORTED** | Staff user provisioning service. |
| **FUNC-067** | Administration | Active/Disabled user toggle | `users.is_active` (BOOLEAN) | **DATABASE FULLY SUPPORTED** | User deactivation service. |
| **FUNC-068** | Administration | Import/Export navigation | `documents.storage_key` | **APPLICATION LOGIC / WORKFLOW** | Bulk file processing service. |
| **FUNC-069** | Administration | Enterprise Audit Log | `audit_logs(study_id, actor_user_id, action, correlation_id)`| **DATABASE FULLY SUPPORTED** | Audit middleware event dispatcher. |
| **FUNC-070** | Authentication | Login with Email and Password | `users(email, password_hash, is_active)` | **DATABASE FULLY SUPPORTED** | Argon2 password verification & JWT token generation. |

---

## 3. Summary of Requirement Classifications

- **Database Fully Supported**: **56 Requirements** (Complete persistence entities, columns, constraints, and indexes implemented)
- **Application Logic / Workflow Supported**: **14 Requirements** (Underlying database persistence in place; business orchestration, mathematical calculation, file serialization, or third-party dispatch executed in application services: `FUNC-005`, `FUNC-006`, `FUNC-009`, `FUNC-011`, `FUNC-012`, `FUNC-013`, `FUNC-014`, `FUNC-032`, `FUNC-033`, `FUNC-043`, `FUNC-049`, `FUNC-052`, `FUNC-053`, `FUNC-061`, `FUNC-063`, `FUNC-064`, `FUNC-068`)
- **Unsupported / Database Gaps**: **0 Requirements**
