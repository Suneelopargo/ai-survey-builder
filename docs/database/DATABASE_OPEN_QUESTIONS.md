# Database Open Decisions & TBD Items

## 1. Overview

Per the Source-of-Truth Rule, any business requirements left unresolved in the official specification are cataloged here as **TBD / Open Decisions**, along with their specific impact on the database schema.

---

## 2. Catalog of Open Decisions

### Open Decision 1: Multi-Organization / Enterprise Multi-Tenancy Hierarchy
- **Requirement Status**: The POC meeting demonstrated Site Admin managing multiple studies within one site environment (`coffeehour.ripplescience.com`). Future enterprise deployments may involve multi-institution consortia with nested hierarchies.
- **Database Decision**:
  - Implemented `organizations` ──< `sites` ──< `studies`.
  - For single-site deployments or the POC, a default organization ("Default Organization") and site ("Main Site") are seeded automatically without requiring complex multi-tenant routing in the application layer.
- **Risk / Impact**: Zero schema redesign required when full multi-tenancy is activated.

---

### Open Decision 2: Participant Multi-Study Participation Policy
- **Requirement Status**: `studies.multi_study_participation_allowed` checkbox exists in study settings. Some clinical trials strictly prohibit concurrent participation in other drug trials, while observational registries encourage it.
- **Database Decision**:
  - Implemented the `participants` (global master registry) ↔ `participant_studies` (study-specific enrollment) junction.
  - The business rule enforcing exclusivity is evaluated in the application service layer using the `multi_study_participation_allowed` flag, while the database schema supports both 1:N and N:M without schema modification.
- **Risk / Impact**: Fully normalized and flexible.

---

### Open Decision 3: eConsent Counter-Signing Requirements
- **Requirement Status**: Checkbox `Enable eConsent Counter Signing` is present in Survey Creator settings. Full counter-signing workflow was noted as out-of-scope for POC v1.
- **Database Decision**:
  - `participant_consents` table includes nullable `counter_signed_by_user_id` (FK to `users.id`) and `counter_signed_at` (`TIMESTAMPTZ`).
  - Allows storing counter-signatures in subsequent development phases without any schema migration.
- **Risk / Impact**: None.

---

### Open Decision 4: Global Participant Variable Deduplication & Conflict Resolution
- **Requirement Status**: When an external public survey submitter submits a survey marked as "Global Submission", the system links answers to registry variables. If a participant already exists with conflicting demographic data (e.g. updated phone number), the conflict resolution strategy is TBD.
- **Database Decision**:
  - `participant_variable_values` stores variable values per `participant_study_id` with timestamps and `response_id` provenance.
  - `participants` stores the master registry profile.
  - Conflict resolution (overwrite vs staff review queue) can be decided in the application layer without altering the database schema.
- **Risk / Impact**: Provenance is fully preserved via `response_id`.
