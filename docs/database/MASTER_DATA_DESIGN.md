# Master & Reference Data Design

## 1. Overview

Master and reference data represent the foundational domain catalogs and initial system entities required for the EnrollNow platform to operate deterministically.

---

## 2. Seed & Reference Catalogs

### 2.1 Default Organization & Site
- **Organization**:
  - `name`: "Default Organization"
  - `code`: "DEFAULT_ORG"
  - `is_active`: `true`
- **Site**:
  - `name`: "Main Clinical Site"
  - `code`: "MAIN_SITE"
  - `time_zone`: "America/New_York"
  - `is_active`: `true`

---

### 2.2 Standard Global User Roles
Stored in `users.role` with application-level RBAC:
1. `ADMIN`: Full platform administrative access, study creation, team management, audit review.
2. `SITE_MANAGER`: Site-level management, study configuration, staff assignment.
3. `REGISTRY`: Access to site-wide participant registry, search, and cross-study recruitments.
4. `STUDY_STAFF`: Study-level coordinator / investigator access to assigned studies.
5. `USER`: Standard respondent / survey taker account (backward-compatible).

---

### 2.3 Default Study Participant Statuses
When a new study is created, the following standard statuses are automatically initialized in `participant_statuses`:

| Status Name | Stage / Category | Is Default | Active in Study | Display Order | Purpose / Funnel Stage |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Potential Participants** | `POTENTIAL` | `true` | `false` | 0 | Default landing status for newly submitted intake surveys. |
| **Interested** | `POTENTIAL` | `false` | `false` | 1 | Pre-screened candidates expressing initial interest. |
| **Screen Pass** | `POTENTIAL` | `false` | `false` | 2 | Candidates who passed survey inclusion criteria. |
| **Screen Fail** | `POTENTIAL` | `false` | `false` | 3 | Candidates disqualified by survey exclusion logic. |
| **Consent Scheduled** | `POTENTIAL` | `false` | `false` | 4 | Eligible candidates scheduled for eConsent / visit. |
| **Enrolled Participants** | `ENROLLED` | `false` | `true` | 5 | Fully consented and officially active trial subjects. |

---

### 2.4 Standard Custom Variables (Clinical Data Dictionary)
When a study is created, standard variables are initialized in `study_custom_variables`:

| Variable Name | Data Type | Is Global | Is Consent | Options | Description |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `Smoker` | `SINGLE_SELECT` | `false` | `false` | `["Yes", "No", "Former Smoker"]` | Tobacco usage inclusion variable. |
| `Diabetes_` | `SINGLE_SELECT` | `false` | `false` | `["Type 1", "Type 2", "Gestational", "None"]` | Diabetes diagnostic variable. |
| `First_Name` | `TEXT` | `true` | `false` | `[]` | Auto-linked subject first name. |
| `Last_Name` | `TEXT` | `true` | `false` | `[]` | Auto-linked subject last name. |
| `Patient_Signature` | `TEXT` | `false` | `true` | `[]` | eConsent signature data capture. |

---

### 2.5 Standard Study Scheduling Events
When a study is created, default event templates are available in `study_events`:
1. `Intake / Screening Call` (30 min)
2. `Consent Visit` (45 min)
3. `Baseline Assessment` (60 min)
