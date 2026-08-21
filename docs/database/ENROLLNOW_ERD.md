# EnrollNow Entity Relationship Diagram (ERD)

## 1. High-Level Domain Architecture ERD

```mermaid
graph TD
    subgraph Multi_Tenancy ["1. Multi-Tenancy & Governance"]
        ORG[Organizations] --> SITE[Sites]
        ORG --> USR[Users]
        SITE --> STUDY_SITE[Study Sites]
        USR --> STUDY_USR[Study Staff]
    end

    subgraph Study_Core ["2. Study Protocol & Configuration"]
        STUDY[Studies]
        STUDY --> STUDY_SITE
        STUDY --> STUDY_USR
        STUDY --> STAT[Participant Statuses]
        STUDY --> VAR[Custom Variables]
        STUDY --> EVT[Study Events]
        STUDY --> COM_TMPL[Comms Templates]
    end

    subgraph Participant_Pipeline ["3. Participant Recruitment Pipeline"]
        PART[Participants Registry]
        PART --> ENROLL[Participant Studies / Enrollment]
        STUDY --> ENROLL
        STAT --> ENROLL
        ENROLL --> VAR_VAL[Participant Variable Values]
        VAR --> VAR_VAL
        ENROLL --> PART_EVT[Participant Events]
        ENROLL --> TSK[Tasks]
        ENROLL --> CONSENT[Participant Consents]
    end

    subgraph Survey_Engine ["4. Survey & Intake Engine"]
        SURVEY[Surveys]
        STUDY --> SURVEY
        SURVEY --> SVER[Survey Versions]
        SURVEY --> QUES[Questions]
        VAR --> QUES
        QUES --> OPTS[Question Options]
        SURVEY --> LOGIC[Inclusion / Branching Logic Rules]
        LOGIC --> STAT
    end

    subgraph Submissions_Audit ["5. Intake Submissions & Compliance"]
        SURVEY --> RESP[Responses]
        SVER --> RESP
        ENROLL --> RESP
        RESP --> ANS[Response Answers]
        RESP --> VAR_VAL
        CONSENT --> DOC[Documents]
        STUDY --> AUDIT[Enterprise Audit Logs]
        USR --> AUDIT
    end
```

---

## 2. Detailed Relational ERD

The detailed entity relationship diagram with primary keys, foreign keys, and cardinalities is maintained in [ENROLLNOW_ERD.mmd](file:///d:/ProjectsWorkSpace/POCSCode/ai-survey-builder/docs/database/ENROLLNOW_ERD.mmd).

### Key Cardinalities & Invariants
1. **`organizations` 1 ──< N `sites`**: One organization contains one or more research clinical sites.
2. **`studies` N ──< N `sites`** (via `study_sites`): A multi-center study can be conducted across multiple clinical sites.
3. **`studies` 1 ──< N `participant_statuses`**: Each study configures its own recruitment funnel statuses (e.g. `Potential Participants`, `Screen Pass`, `Screen Fail`, `Consent Scheduled`, `Enrolled`).
4. **`studies` 1 ──< N `study_custom_variables`**: Each study defines custom variables (e.g. `Smoker`, `Diabetes_`) that act as data contracts with survey questions.
5. **`participants` 1 ──< N `participant_studies`**: A participant registered in the site-wide registry can be enrolled in one or more studies.
6. **`surveys` 1 ──< N `survey_versions`**: Publishing a survey creates an immutable version snapshot.
7. **`surveys` 1 ──< N `questions` 1 ──< N `question_options`**: Normalized survey question and choice structures.
8. **`questions` N ─── 0..1 `study_custom_variables`**: Questions link to custom variables, enabling submitted answers to automatically hydrate participant profile cards.
9. **`logic_rules` N ─── 0..1 `participant_statuses`**: Logic rules evaluate answers and automatically transition the participant's pipeline status (`Screen Pass` vs `Screen Fail`).
10. **`participant_studies` 1 ──< N `responses` 1 ──< N `response_answers`**: Responses record intake sessions and answer values without duplicating person identity.
