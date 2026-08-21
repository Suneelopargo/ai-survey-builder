import pytest
from datetime import datetime, date
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.models import (
    Base,
    Organization,
    Site,
    User,
    Study,
    StudySite,
    StudyUser,
    ParticipantStatus,
    StudyCustomVariable,
    StudyRecruitmentCriterion,
    StudyContactRelationship,
    StudyEvent,
    BulkTaskGroup,
    CommunicationTemplate,
    ReportDefinition,
    Participant,
    ParticipantStudy,
    ParticipantVariableValue,
    ParticipantContact,
    ParticipantEvent,
    Task,
    CommunicationLog,
    Document,
    ParticipantConsent,
    Survey,
    SurveyVersion,
    Question,
    QuestionOption,
    LogicRule,
    SurveySection,
    SurveyAssignment,
    Response,
    ResponseAnswer,
    AuditLog,
)


def test_enrollnow_all_models_registered_in_metadata():
    """Verify that all 33 target tables are registered in SQLAlchemy Base.metadata."""
    expected_tables = {
        "organizations",
        "sites",
        "users",
        "studies",
        "study_sites",
        "study_users",
        "participant_statuses",
        "study_custom_variables",
        "study_recruitment_criteria",
        "study_contact_relationships",
        "study_events",
        "bulk_task_groups",
        "communication_templates",
        "report_definitions",
        "participants",
        "participant_studies",
        "participant_variable_values",
        "participant_contacts",
        "participant_events",
        "tasks",
        "communication_logs",
        "documents",
        "participant_consents",
        "surveys",
        "survey_versions",
        "questions",
        "question_options",
        "logic_rules",
        "survey_sections",
        "survey_assignments",
        "responses",
        "response_answers",
        "audit_logs",
    }
    registered = set(Base.metadata.tables.keys())
    for table_name in expected_tables:
        assert table_name in registered, f"Missing table in metadata: {table_name}"


def test_enrollnow_relational_lifecycle_and_constraints(db_session):
    """Verify complete relational graph creation, foreign key navigation, and positive lifecycle."""
    # 1. Organization & Site
    org = Organization(name="General Hospital Research", code="GHR_001")
    db_session.add(org)
    db_session.flush()

    site = Site(organization_id=org.id, name="Oncology Trial Unit", code="SITE_ONC_1", time_zone="America/New_York")
    db_session.add(site)
    db_session.flush()

    # 2. Staff User
    staff = User(
        organization_id=org.id,
        email="coordinator@ghr.org",
        password_hash="hash_coord",
        role="STUDY_STAFF",
        first_name="Jane",
        last_name="Coordinator",
    )
    db_session.add(staff)
    db_session.flush()

    # 3. Study & Study-Site / Study-User junctions
    study = Study(
        short_name="Amit Demo",
        full_name="Demonstration Clinical Trial Protocol 2026",
        irb_number="IRB-2026-9988",
        target_sample_size=100,
        recruitment_start_date=date(2026, 1, 1),
        calendar_type="Google",
    )
    db_session.add(study)
    db_session.flush()

    study_site = StudySite(study_id=study.id, site_id=site.id)
    study_user = StudyUser(study_id=study.id, user_id=staff.id, role="COORDINATOR")
    db_session.add_all([study_site, study_user])

    # 4. Statuses, Criteria, Relationships & Custom Variables
    status_pass = ParticipantStatus(study_id=study.id, name="Screen Pass", category="POTENTIAL", display_order=2)
    status_fail = ParticipantStatus(study_id=study.id, name="Screen Fail", category="POTENTIAL", display_order=3)
    status_enrolled = ParticipantStatus(study_id=study.id, name="Enrolled Participants", category="ENROLLED", is_active_in_study=True, display_order=5)
    db_session.add_all([status_pass, status_fail, status_enrolled])
    db_session.flush()

    crit_age = StudyRecruitmentCriterion(study_id=study.id, criterion_type="AGE", name="Adults 18-65", sample_size=80, min_age=18, max_age=65)
    rel_parent = StudyContactRelationship(study_id=study.id, name="Parent/Guardian", is_default=True)
    db_session.add_all([crit_age, rel_parent])

    var_smoker = StudyCustomVariable(
        study_id=study.id,
        name="Smoker",
        data_type="SINGLE_SELECT",
        options_json='["Yes", "No", "Former"]',
        description="Tobacco smoking status",
    )
    db_session.add(var_smoker)
    db_session.flush()

    # 5. Participant Registry & Study Enrollment
    participant = Participant(
        first_name="John",
        last_name="Baptist",
        email="john.baptist@test.com",
        phone="+15550199",
        date_of_birth=date(1985, 5, 20),
        sex_gender="Male",
    )
    db_session.add(participant)
    db_session.flush()

    enrollment = ParticipantStudy(
        participant_id=participant.id,
        study_id=study.id,
        site_id=site.id,
        study_participant_id="SUBJ-001",
        stage="POTENTIAL",
        status_id=status_pass.id,
        recruitment_source="Ad Campaign",
    )
    db_session.add(enrollment)
    db_session.flush()

    # 6. Participant Contact log
    contact_log = ParticipantContact(
        participant_study_id=enrollment.id,
        contacted_by_user_id=staff.id,
        contact_type="Phone Call",
        method="Phone",
        spoke_to="Self",
        regarding="Intake screening",
        outcome="Screen Pass confirmed",
        comments="Participant confirmed eligibility details",
    )
    db_session.add(contact_log)

    # 7. Survey, Version, Question, Options, and Logic Rule
    survey = Survey(
        study_id=study.id,
        title="Smoking Cessation Screening Intake",
        description="Clinical screening questionnaire",
        status="PUBLISHED",
        enable_econsent_countersign=True,
    )
    db_session.add(survey)
    db_session.flush()

    version = SurveyVersion(
        survey_id=survey.id,
        version_number=1,
        definition_json='{"title": "Smoking Cessation Screening"}',
        published_by_user_id=staff.id,
    )
    db_session.add(version)
    db_session.flush()

    q_smoker = Question(
        survey_id=survey.id,
        custom_variable_id=var_smoker.id,
        position=0,
        type="Single Choice",
        text="Are you a current smoker?",
        required=True,
        options_json='["Yes", "No"]',
    )
    db_session.add(q_smoker)
    db_session.flush()

    opt1 = QuestionOption(question_id=q_smoker.id, label="Yes", value="Yes", position=0)
    opt2 = QuestionOption(question_id=q_smoker.id, label="No", value="No", position=1)
    db_session.add_all([opt1, opt2])

    rule_fail = LogicRule(
        survey_id=survey.id,
        if_question_id=q_smoker.id,
        condition="is",
        value="Yes",
        then_action="SET_STATUS",
        then_status_id=status_fail.id,
    )
    db_session.add(rule_fail)
    db_session.flush()

    # 8. Response Submission & Participant Variable Hydration
    resp = Response(
        survey_id=survey.id,
        survey_version_id=version.id,
        study_id=study.id,
        participant_id=participant.id,
        participant_study_id=enrollment.id,
        submission_type="EXTERNAL",
        status="COMPLETED",
    )
    db_session.add(resp)
    db_session.flush()

    ans = ResponseAnswer(response_id=resp.id, question_id=q_smoker.id, value="No")
    db_session.add(ans)

    var_val = ParticipantVariableValue(
        participant_study_id=enrollment.id,
        custom_variable_id=var_smoker.id,
        response_id=resp.id,
        value="No",
    )
    db_session.add(var_val)
    db_session.flush()

    # 9. Document & Participant Consent
    doc = Document(
        file_name="econsent_signed_SUBJ001.pdf",
        storage_key="consents/2026/08/subj001_signed.pdf",
        content_type="application/pdf",
        file_size_bytes=1048576,
    )
    db_session.add(doc)
    db_session.flush()

    consent = ParticipantConsent(
        participant_study_id=enrollment.id,
        survey_id=survey.id,
        signature_data="data:image/svg+xml;base64,PHN2Zw...",
        counter_signed_by_user_id=staff.id,
        counter_signed_at=datetime.now(),
        pdf_document_id=doc.id,
    )
    db_session.add(consent)

    # 10. Task, Report Definition & Audit Log
    task = Task(
        study_id=study.id,
        participant_study_id=enrollment.id,
        assigned_to_user_id=staff.id,
        title="Schedule Baseline Visit",
        status="PENDING",
    )
    report = ReportDefinition(
        study_id=study.id,
        created_by_user_id=staff.id,
        name="Study Recruitment Funnel Summary",
        measure="PARTICIPANT_COUNT",
        dimensions_json='["stage", "status"]',
    )
    audit = AuditLog(
        study_id=study.id,
        survey_id=survey.id,
        actor_user_id=staff.id,
        action="PARTICIPANT_SCREENED",
        entity_type="PARTICIPANT",
        entity_id=participant.id,
        correlation_id="corr-audit-001",
        details_json='{"status": "Screen Pass"}',
    )
    db_session.add_all([task, report, audit])
    db_session.commit()

    # 11. Verification of relationships
    queried_study = db_session.scalar(select(Study).where(Study.short_name == "Amit Demo"))
    assert queried_study is not None
    assert len(queried_study.statuses) == 3
    assert len(queried_study.custom_variables) == 1
    assert len(queried_study.recruitment_criteria) == 1
    assert len(queried_study.contact_relationships) == 1
    assert len(queried_study.enrollments) == 1
    assert len(queried_study.report_definitions) == 1
    assert queried_study.enrollments[0].participant.first_name == "John"
    assert len(queried_study.enrollments[0].contacts) == 1
    assert queried_study.enrollments[0].variable_values[0].value == "No"
    assert queried_study.enrollments[0].consents[0].pdf_document.file_name == "econsent_signed_SUBJ001.pdf"


def test_unique_constraints_enforced(db_session):
    """Verify that business unique constraints raise IntegrityError on duplicate insertion."""
    study = Study(short_name="Exclusive Study")
    db_session.add(study)
    db_session.flush()

    part = Participant(first_name="Alice", last_name="Smith", email="alice@test.com")
    db_session.add(part)
    db_session.flush()

    status = ParticipantStatus(study_id=study.id, name="Default Potential", category="POTENTIAL")
    db_session.add(status)
    db_session.flush()

    enr1 = ParticipantStudy(participant_id=part.id, study_id=study.id, status_id=status.id)
    db_session.add(enr1)
    db_session.commit()

    # Attempt duplicate enrollment in same study
    enr2 = ParticipantStudy(participant_id=part.id, study_id=study.id, status_id=status.id)
    db_session.add(enr2)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_cross_study_status_integrity_prevention(db_session):
    """Negative test: verify that assigning a status from Study B to an enrollment in Study A is blocked."""
    study_a = Study(short_name="Study Alpha")
    study_b = Study(short_name="Study Beta")
    db_session.add_all([study_a, study_b])
    db_session.flush()

    status_b = ParticipantStatus(study_id=study_b.id, name="Beta Status", category="POTENTIAL")
    part = Participant(first_name="Bob", last_name="Jones", email="bob@test.com")
    db_session.add_all([status_b, part])
    db_session.flush()

    # Attempt to enroll Bob in Study A using status from Study B
    invalid_enrollment = ParticipantStudy(
        participant_id=part.id,
        study_id=study_a.id,
        status_id=status_b.id,
    )
    db_session.add(invalid_enrollment)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_cross_study_task_integrity_prevention(db_session):
    """Negative test: verify that a task referencing Study B cannot be linked to a participant in Study A."""
    study_a = Study(short_name="Study Alpha 2")
    study_b = Study(short_name="Study Beta 2")
    db_session.add_all([study_a, study_b])
    db_session.flush()

    status_a = ParticipantStatus(study_id=study_a.id, name="Alpha Status", category="POTENTIAL")
    part = Participant(first_name="Alice", last_name="Walker", email="alice.w@test.com")
    db_session.add_all([status_a, part])
    db_session.flush()

    enr_a = ParticipantStudy(participant_id=part.id, study_id=study_a.id, status_id=status_a.id)
    db_session.add(enr_a)
    db_session.flush()

    # Attempt to create a task in Study B pointing to an enrollment in Study A
    invalid_task = Task(
        study_id=study_b.id,
        participant_study_id=enr_a.id,
        title="Invalid Cross-Study Task",
    )
    db_session.add(invalid_task)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()


def test_cross_study_site_integrity_prevention(db_session):
    """Negative test: verify that assigning a site belonging only to Study B to an enrollment in Study A is blocked."""
    org = Organization(name="Test Org", code="TORG")
    site_b = Site(organization=org, name="Site Beta", code="SITE_B")
    study_a = Study(short_name="Study Alpha 3")
    study_b = Study(short_name="Study Beta 3")
    db_session.add_all([org, site_b, study_a, study_b])
    db_session.flush()

    # Associate site_b ONLY with study_b
    study_site_b = StudySite(study_id=study_b.id, site_id=site_b.id)
    status_a = ParticipantStatus(study_id=study_a.id, name="Alpha Status 3", category="POTENTIAL")
    part = Participant(first_name="Charlie", last_name="Chaplin", email="charlie@test.com")
    db_session.add_all([study_site_b, status_a, part])
    db_session.flush()

    # Attempt to enroll Charlie in Study A with Site B
    invalid_enrollment = ParticipantStudy(
        participant_id=part.id,
        study_id=study_a.id,
        status_id=status_a.id,
        site_id=site_b.id,
    )
    db_session.add(invalid_enrollment)
    with pytest.raises(IntegrityError):
        db_session.commit()
    db_session.rollback()

