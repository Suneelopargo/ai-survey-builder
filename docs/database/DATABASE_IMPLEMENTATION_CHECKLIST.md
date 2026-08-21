# Database Implementation Checklist & Quality Gate

This checklist verifies all architectural and integrity invariants before applying migrations.

| Item | Requirement / Verification Criterion | Status | Evidence / Location |
| :---: | :--- | :---: | :--- |
| **1** | Every target table has a documented business purpose | **PASS** | `ENROLLNOW_DATA_DICTIONARY.md` (Sections 1-7) |
| **2** | Every table is justified by an official requirement | **PASS** | `REQUIREMENT_DATABASE_TRACEABILITY.md` |
| **3** | Every relationship is modeled with an explicit foreign key | **PASS** | All FKs defined with explicit `ON DELETE` rules |
| **4** | Many-to-many relationships use proper junction entities | **PASS** | `study_sites`, `study_users`, `participant_studies` |
| **5** | Mandatory "No Duplicate Person Data" rule enforced | **PASS** | `DATABASE_NORMALIZATION_DECISIONS.md` (Section 2) |
| **6** | 3NF achieved for all transactional entities | **PASS** | Fully normalized entities with surrogate keys |
| **7** | Intentional denormalizations and snapshots documented | **PASS** | `communication_logs.recipient_address`, `participant_consents.signature_data`, `survey_versions.definition_json` |
| **8** | Primary keys consistent across all tables | **PASS** | Auto-incrementing integer sequences |
| **9** | Foreign keys consistent and explicit | **PASS** | Consistent `snake_case` naming (`<entity>_id`) |
| **10** | Nullability reviewed per column | **PASS** | Required fields enforced at database level |
| **11** | Unique business constraints defined | **PASS** | Unique codes, emails, short names, tokens, composite keys |
| **12** | Check constraints defined for enumerated stages | **PASS** | `category IN ('POTENTIAL', 'ENROLLED')`, `submission_type IN ('INTERNAL', 'EXTERNAL')` |
| **13** | Foreign key delete behaviors reviewed | **PASS** | Strict distinction between `CASCADE`, `RESTRICT`, and `SET NULL` |
| **14** | Indexes designed for high-frequency lookup columns | **PASS** | B-tree indexes on foreign keys, tokens, statuses, emails |
| **15** | Enterprise audit model defined | **PASS** | Extended `audit_logs` supporting actor, entity, correlation ID |
| **16** | Survey versioning model defined | **PASS** | Immutable `survey_versions` for published forms |
| **17** | Existing data preservation mapped | **PASS** | `CURRENT_TO_TARGET_MAPPING.md` |
| **18** | Zero destructive migrations planned | **PASS** | All new columns on existing tables are nullable or have defaults |
| **19** | Requirements traceability complete | **PASS** | Mapped to `EnrollNow_Functional_Scope_Annex_Draft.docx` |
| **20** | Open / TBD decisions documented | **PASS** | `DATABASE_OPEN_QUESTIONS.md` |
