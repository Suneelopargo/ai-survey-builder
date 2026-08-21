--
-- PostgreSQL database dump
--

\restrict aRIW93zeasSefbDzQ0vGnAr9WNUdYRWbQumvrNg2ZEztGfv3oFNS8AlNrb1dYLl

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-08-21 23:12:17

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 225 (class 1259 OID 20763)
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


ALTER TABLE public.alembic_version OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 20844)
-- Name: audit_logs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.audit_logs (
    id integer NOT NULL,
    survey_id integer,
    action character varying(50) NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    study_id integer,
    actor_user_id integer,
    entity_type character varying(50) DEFAULT 'SURVEY'::character varying NOT NULL,
    entity_id integer,
    correlation_id character varying(64),
    ip_address character varying(45),
    details_json text DEFAULT '{}'::text NOT NULL
);


ALTER TABLE public.audit_logs OWNER TO postgres;

--
-- TOC entry 232 (class 1259 OID 20843)
-- Name: audit_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.audit_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.audit_logs_id_seq OWNER TO postgres;

--
-- TOC entry 5598 (class 0 OID 0)
-- Dependencies: 232
-- Name: audit_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.audit_logs_id_seq OWNED BY public.audit_logs.id;


--
-- TOC entry 261 (class 1259 OID 21570)
-- Name: bulk_task_groups; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.bulk_task_groups (
    id integer NOT NULL,
    study_id integer NOT NULL,
    name character varying(100) NOT NULL,
    trigger_event_id integer
);


ALTER TABLE public.bulk_task_groups OWNER TO postgres;

--
-- TOC entry 260 (class 1259 OID 21569)
-- Name: bulk_task_groups_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.bulk_task_groups_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.bulk_task_groups_id_seq OWNER TO postgres;

--
-- TOC entry 5599 (class 0 OID 0)
-- Dependencies: 260
-- Name: bulk_task_groups_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.bulk_task_groups_id_seq OWNED BY public.bulk_task_groups.id;


--
-- TOC entry 283 (class 1259 OID 21910)
-- Name: communication_logs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.communication_logs (
    id integer NOT NULL,
    study_id integer NOT NULL,
    participant_id integer NOT NULL,
    template_id integer,
    recipient_address character varying(255) NOT NULL,
    channel character varying(20) DEFAULT 'EMAIL'::character varying NOT NULL,
    status character varying(30) DEFAULT 'SENT'::character varying NOT NULL,
    sent_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.communication_logs OWNER TO postgres;

--
-- TOC entry 282 (class 1259 OID 21909)
-- Name: communication_logs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.communication_logs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.communication_logs_id_seq OWNER TO postgres;

--
-- TOC entry 5600 (class 0 OID 0)
-- Dependencies: 282
-- Name: communication_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.communication_logs_id_seq OWNED BY public.communication_logs.id;


--
-- TOC entry 263 (class 1259 OID 21591)
-- Name: communication_templates; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.communication_templates (
    id integer NOT NULL,
    study_id integer NOT NULL,
    name character varying(100) NOT NULL,
    channel character varying(20) DEFAULT 'EMAIL'::character varying NOT NULL,
    subject character varying(255),
    body_template text DEFAULT ''::text NOT NULL,
    trigger_event_id integer,
    days_after_event integer DEFAULT 0 NOT NULL
);


ALTER TABLE public.communication_templates OWNER TO postgres;

--
-- TOC entry 262 (class 1259 OID 21590)
-- Name: communication_templates_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.communication_templates_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.communication_templates_id_seq OWNER TO postgres;

--
-- TOC entry 5601 (class 0 OID 0)
-- Dependencies: 262
-- Name: communication_templates_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.communication_templates_id_seq OWNED BY public.communication_templates.id;


--
-- TOC entry 249 (class 1259 OID 21426)
-- Name: documents; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.documents (
    id integer NOT NULL,
    file_name character varying(255) NOT NULL,
    storage_key character varying(255) NOT NULL,
    content_type character varying(100) NOT NULL,
    file_size_bytes bigint NOT NULL,
    checksum_sha256 character varying(64),
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.documents OWNER TO postgres;

--
-- TOC entry 248 (class 1259 OID 21425)
-- Name: documents_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.documents_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.documents_id_seq OWNER TO postgres;

--
-- TOC entry 5602 (class 0 OID 0)
-- Dependencies: 248
-- Name: documents_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.documents_id_seq OWNED BY public.documents.id;


--
-- TOC entry 224 (class 1259 OID 20746)
-- Name: logic_rules; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.logic_rules (
    id integer NOT NULL,
    survey_id integer NOT NULL,
    if_question_id integer NOT NULL,
    condition character varying(30) NOT NULL,
    value character varying(255) NOT NULL,
    then_question_id integer,
    then_action character varying(30) DEFAULT 'SHOW_QUESTION'::character varying NOT NULL,
    then_status_id integer
);


ALTER TABLE public.logic_rules OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 20745)
-- Name: logic_rules_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.logic_rules_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.logic_rules_id_seq OWNER TO postgres;

--
-- TOC entry 5603 (class 0 OID 0)
-- Dependencies: 223
-- Name: logic_rules_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.logic_rules_id_seq OWNED BY public.logic_rules.id;


--
-- TOC entry 239 (class 1259 OID 21310)
-- Name: organizations; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.organizations (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    code character varying(50) NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.organizations OWNER TO postgres;

--
-- TOC entry 238 (class 1259 OID 21309)
-- Name: organizations_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.organizations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.organizations_id_seq OWNER TO postgres;

--
-- TOC entry 5604 (class 0 OID 0)
-- Dependencies: 238
-- Name: organizations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.organizations_id_seq OWNED BY public.organizations.id;


--
-- TOC entry 285 (class 1259 OID 21944)
-- Name: participant_consents; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participant_consents (
    id integer NOT NULL,
    participant_study_id integer NOT NULL,
    survey_id integer NOT NULL,
    signature_data text NOT NULL,
    signed_at timestamp with time zone DEFAULT now(),
    counter_signed_by_user_id integer,
    counter_signed_at timestamp with time zone,
    pdf_document_id integer
);


ALTER TABLE public.participant_consents OWNER TO postgres;

--
-- TOC entry 284 (class 1259 OID 21943)
-- Name: participant_consents_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participant_consents_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participant_consents_id_seq OWNER TO postgres;

--
-- TOC entry 5605 (class 0 OID 0)
-- Dependencies: 284
-- Name: participant_consents_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participant_consents_id_seq OWNED BY public.participant_consents.id;


--
-- TOC entry 277 (class 1259 OID 21816)
-- Name: participant_contacts; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participant_contacts (
    id integer NOT NULL,
    participant_study_id integer NOT NULL,
    contacted_by_user_id integer,
    contact_type character varying(50) DEFAULT 'Phone Call'::character varying NOT NULL,
    contact_datetime timestamp with time zone DEFAULT now(),
    method character varying(50),
    spoke_to character varying(100),
    regarding character varying(255),
    outcome character varying(100),
    comments text DEFAULT ''::text NOT NULL,
    status character varying(50) DEFAULT 'COMPLETED'::character varying NOT NULL,
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.participant_contacts OWNER TO postgres;

--
-- TOC entry 276 (class 1259 OID 21815)
-- Name: participant_contacts_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participant_contacts_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participant_contacts_id_seq OWNER TO postgres;

--
-- TOC entry 5606 (class 0 OID 0)
-- Dependencies: 276
-- Name: participant_contacts_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participant_contacts_id_seq OWNED BY public.participant_contacts.id;


--
-- TOC entry 279 (class 1259 OID 21847)
-- Name: participant_events; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participant_events (
    id integer NOT NULL,
    participant_study_id integer NOT NULL,
    study_event_id integer NOT NULL,
    scheduled_at timestamp with time zone NOT NULL,
    status character varying(30) DEFAULT 'SCHEDULED'::character varying NOT NULL,
    completed_at timestamp with time zone
);


ALTER TABLE public.participant_events OWNER TO postgres;

--
-- TOC entry 278 (class 1259 OID 21846)
-- Name: participant_events_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participant_events_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participant_events_id_seq OWNER TO postgres;

--
-- TOC entry 5607 (class 0 OID 0)
-- Dependencies: 278
-- Name: participant_events_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participant_events_id_seq OWNED BY public.participant_events.id;


--
-- TOC entry 251 (class 1259 OID 21442)
-- Name: participant_statuses; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participant_statuses (
    id integer NOT NULL,
    study_id integer NOT NULL,
    name character varying(100) NOT NULL,
    category character varying(30) DEFAULT 'POTENTIAL'::character varying NOT NULL,
    is_active_in_study boolean DEFAULT false NOT NULL,
    is_default boolean DEFAULT false NOT NULL,
    display_order integer DEFAULT 0 NOT NULL
);


ALTER TABLE public.participant_statuses OWNER TO postgres;

--
-- TOC entry 250 (class 1259 OID 21441)
-- Name: participant_statuses_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participant_statuses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participant_statuses_id_seq OWNER TO postgres;

--
-- TOC entry 5608 (class 0 OID 0)
-- Dependencies: 250
-- Name: participant_statuses_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participant_statuses_id_seq OWNED BY public.participant_statuses.id;


--
-- TOC entry 269 (class 1259 OID 21675)
-- Name: participant_studies; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participant_studies (
    id integer NOT NULL,
    participant_id integer NOT NULL,
    study_id integer NOT NULL,
    site_id integer,
    study_participant_id character varying(100),
    stage character varying(30) DEFAULT 'POTENTIAL'::character varying NOT NULL,
    status_id integer NOT NULL,
    recruitment_source character varying(100),
    enrolled_at timestamp with time zone,
    withdrawn_at timestamp with time zone,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.participant_studies OWNER TO postgres;

--
-- TOC entry 268 (class 1259 OID 21674)
-- Name: participant_studies_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participant_studies_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participant_studies_id_seq OWNER TO postgres;

--
-- TOC entry 5609 (class 0 OID 0)
-- Dependencies: 268
-- Name: participant_studies_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participant_studies_id_seq OWNED BY public.participant_studies.id;


--
-- TOC entry 275 (class 1259 OID 21781)
-- Name: participant_variable_values; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participant_variable_values (
    id integer NOT NULL,
    participant_study_id integer NOT NULL,
    custom_variable_id integer NOT NULL,
    response_id integer,
    value text DEFAULT ''::text NOT NULL,
    updated_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.participant_variable_values OWNER TO postgres;

--
-- TOC entry 274 (class 1259 OID 21780)
-- Name: participant_variable_values_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participant_variable_values_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participant_variable_values_id_seq OWNER TO postgres;

--
-- TOC entry 5610 (class 0 OID 0)
-- Dependencies: 274
-- Name: participant_variable_values_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participant_variable_values_id_seq OWNED BY public.participant_variable_values.id;


--
-- TOC entry 267 (class 1259 OID 21654)
-- Name: participants; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.participants (
    id integer NOT NULL,
    first_name character varying(100) NOT NULL,
    last_name character varying(100) NOT NULL,
    email character varying(255),
    phone character varying(50),
    date_of_birth date,
    sex_gender character varying(50),
    ethnicity character varying(50),
    race character varying(50),
    contact_preference character varying(50) DEFAULT 'EMAIL'::character varying,
    availability_status character varying(50) DEFAULT 'AVAILABLE'::character varying NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.participants OWNER TO postgres;

--
-- TOC entry 266 (class 1259 OID 21653)
-- Name: participants_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.participants_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.participants_id_seq OWNER TO postgres;

--
-- TOC entry 5611 (class 0 OID 0)
-- Dependencies: 266
-- Name: participants_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.participants_id_seq OWNED BY public.participants.id;


--
-- TOC entry 273 (class 1259 OID 21760)
-- Name: question_options; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.question_options (
    id integer NOT NULL,
    question_id integer NOT NULL,
    label character varying(255) NOT NULL,
    value character varying(255) NOT NULL,
    "position" integer DEFAULT 0 NOT NULL
);


ALTER TABLE public.question_options OWNER TO postgres;

--
-- TOC entry 272 (class 1259 OID 21759)
-- Name: question_options_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.question_options_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.question_options_id_seq OWNER TO postgres;

--
-- TOC entry 5612 (class 0 OID 0)
-- Dependencies: 272
-- Name: question_options_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.question_options_id_seq OWNED BY public.question_options.id;


--
-- TOC entry 222 (class 1259 OID 20725)
-- Name: questions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.questions (
    id integer NOT NULL,
    survey_id integer NOT NULL,
    "position" integer NOT NULL,
    type character varying(50) NOT NULL,
    text text NOT NULL,
    required boolean NOT NULL,
    options_json text NOT NULL,
    custom_variable_id integer
);


ALTER TABLE public.questions OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 20724)
-- Name: questions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.questions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.questions_id_seq OWNER TO postgres;

--
-- TOC entry 5613 (class 0 OID 0)
-- Dependencies: 221
-- Name: questions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.questions_id_seq OWNED BY public.questions.id;


--
-- TOC entry 265 (class 1259 OID 21620)
-- Name: report_definitions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.report_definitions (
    id integer NOT NULL,
    study_id integer,
    created_by_user_id integer,
    name character varying(255) NOT NULL,
    measure character varying(100) DEFAULT 'PARTICIPANT_COUNT'::character varying NOT NULL,
    dimensions_json text DEFAULT '[]'::text NOT NULL,
    filters_json text DEFAULT '[]'::text NOT NULL,
    sort_json text DEFAULT '{}'::text NOT NULL,
    is_pivot boolean DEFAULT false NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.report_definitions OWNER TO postgres;

--
-- TOC entry 264 (class 1259 OID 21619)
-- Name: report_definitions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.report_definitions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.report_definitions_id_seq OWNER TO postgres;

--
-- TOC entry 5614 (class 0 OID 0)
-- Dependencies: 264
-- Name: report_definitions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.report_definitions_id_seq OWNED BY public.report_definitions.id;


--
-- TOC entry 231 (class 1259 OID 20818)
-- Name: response_answers; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.response_answers (
    id integer NOT NULL,
    response_id integer NOT NULL,
    question_id integer NOT NULL,
    value text DEFAULT ''::text NOT NULL
);


ALTER TABLE public.response_answers OWNER TO postgres;

--
-- TOC entry 230 (class 1259 OID 20817)
-- Name: response_answers_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.response_answers_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.response_answers_id_seq OWNER TO postgres;

--
-- TOC entry 5615 (class 0 OID 0)
-- Dependencies: 230
-- Name: response_answers_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.response_answers_id_seq OWNED BY public.response_answers.id;


--
-- TOC entry 229 (class 1259 OID 20798)
-- Name: responses; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.responses (
    id integer NOT NULL,
    survey_id integer NOT NULL,
    status character varying(30) DEFAULT 'COMPLETED'::character varying NOT NULL,
    session_token character varying(128),
    started_at timestamp with time zone DEFAULT now(),
    completed_at timestamp with time zone,
    user_id integer,
    survey_version_id integer,
    study_id integer,
    participant_id integer,
    participant_study_id integer,
    submission_type character varying(30) DEFAULT 'EXTERNAL'::character varying NOT NULL
);


ALTER TABLE public.responses OWNER TO postgres;

--
-- TOC entry 228 (class 1259 OID 20797)
-- Name: responses_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.responses_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.responses_id_seq OWNER TO postgres;

--
-- TOC entry 5616 (class 0 OID 0)
-- Dependencies: 228
-- Name: responses_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.responses_id_seq OWNED BY public.responses.id;


--
-- TOC entry 241 (class 1259 OID 21324)
-- Name: sites; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.sites (
    id integer NOT NULL,
    organization_id integer NOT NULL,
    name character varying(255) NOT NULL,
    code character varying(50) NOT NULL,
    time_zone character varying(50) DEFAULT 'UTC'::character varying NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.sites OWNER TO postgres;

--
-- TOC entry 240 (class 1259 OID 21323)
-- Name: sites_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.sites_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.sites_id_seq OWNER TO postgres;

--
-- TOC entry 5617 (class 0 OID 0)
-- Dependencies: 240
-- Name: sites_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.sites_id_seq OWNED BY public.sites.id;


--
-- TOC entry 243 (class 1259 OID 21347)
-- Name: studies; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.studies (
    id integer NOT NULL,
    short_name character varying(100) NOT NULL,
    full_name character varying(255),
    irb_number character varying(100),
    description text DEFAULT ''::text NOT NULL,
    header_url character varying(500),
    header_url_label character varying(255),
    status character varying(30) DEFAULT 'ACTIVE'::character varying NOT NULL,
    target_sample_size integer DEFAULT 0 NOT NULL,
    recruitment_start_date date,
    recruitment_end_date date,
    multi_study_participation_allowed boolean DEFAULT true NOT NULL,
    calendar_type character varying(50),
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.studies OWNER TO postgres;

--
-- TOC entry 242 (class 1259 OID 21346)
-- Name: studies_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.studies_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.studies_id_seq OWNER TO postgres;

--
-- TOC entry 5618 (class 0 OID 0)
-- Dependencies: 242
-- Name: studies_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.studies_id_seq OWNED BY public.studies.id;


--
-- TOC entry 257 (class 1259 OID 21523)
-- Name: study_contact_relationships; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.study_contact_relationships (
    id integer NOT NULL,
    study_id integer NOT NULL,
    name character varying(100) NOT NULL,
    is_default boolean DEFAULT false NOT NULL
);


ALTER TABLE public.study_contact_relationships OWNER TO postgres;

--
-- TOC entry 256 (class 1259 OID 21522)
-- Name: study_contact_relationships_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.study_contact_relationships_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.study_contact_relationships_id_seq OWNER TO postgres;

--
-- TOC entry 5619 (class 0 OID 0)
-- Dependencies: 256
-- Name: study_contact_relationships_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.study_contact_relationships_id_seq OWNED BY public.study_contact_relationships.id;


--
-- TOC entry 253 (class 1259 OID 21470)
-- Name: study_custom_variables; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.study_custom_variables (
    id integer NOT NULL,
    study_id integer NOT NULL,
    name character varying(100) NOT NULL,
    data_type character varying(50) DEFAULT 'SINGLE_SELECT'::character varying NOT NULL,
    is_global boolean DEFAULT false NOT NULL,
    is_consent boolean DEFAULT false NOT NULL,
    is_blind boolean DEFAULT false NOT NULL,
    options_json text DEFAULT '[]'::text NOT NULL,
    description text DEFAULT ''::text NOT NULL
);


ALTER TABLE public.study_custom_variables OWNER TO postgres;

--
-- TOC entry 252 (class 1259 OID 21469)
-- Name: study_custom_variables_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.study_custom_variables_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.study_custom_variables_id_seq OWNER TO postgres;

--
-- TOC entry 5620 (class 0 OID 0)
-- Dependencies: 252
-- Name: study_custom_variables_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.study_custom_variables_id_seq OWNED BY public.study_custom_variables.id;


--
-- TOC entry 259 (class 1259 OID 21543)
-- Name: study_events; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.study_events (
    id integer NOT NULL,
    study_id integer NOT NULL,
    title character varying(100) NOT NULL,
    duration_minutes integer DEFAULT 30 NOT NULL,
    relative_to_event_id integer,
    display_order integer DEFAULT 0 NOT NULL
);


ALTER TABLE public.study_events OWNER TO postgres;

--
-- TOC entry 258 (class 1259 OID 21542)
-- Name: study_events_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.study_events_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.study_events_id_seq OWNER TO postgres;

--
-- TOC entry 5621 (class 0 OID 0)
-- Dependencies: 258
-- Name: study_events_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.study_events_id_seq OWNED BY public.study_events.id;


--
-- TOC entry 255 (class 1259 OID 21504)
-- Name: study_recruitment_criteria; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.study_recruitment_criteria (
    id integer NOT NULL,
    study_id integer NOT NULL,
    criterion_type character varying(50) NOT NULL,
    name character varying(100) NOT NULL,
    sample_size integer DEFAULT 0 NOT NULL,
    min_age integer,
    max_age integer
);


ALTER TABLE public.study_recruitment_criteria OWNER TO postgres;

--
-- TOC entry 254 (class 1259 OID 21503)
-- Name: study_recruitment_criteria_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.study_recruitment_criteria_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.study_recruitment_criteria_id_seq OWNER TO postgres;

--
-- TOC entry 5622 (class 0 OID 0)
-- Dependencies: 254
-- Name: study_recruitment_criteria_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.study_recruitment_criteria_id_seq OWNED BY public.study_recruitment_criteria.id;


--
-- TOC entry 245 (class 1259 OID 21371)
-- Name: study_sites; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.study_sites (
    id integer NOT NULL,
    study_id integer NOT NULL,
    site_id integer NOT NULL,
    status character varying(30) DEFAULT 'ACTIVE'::character varying NOT NULL
);


ALTER TABLE public.study_sites OWNER TO postgres;

--
-- TOC entry 244 (class 1259 OID 21370)
-- Name: study_sites_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.study_sites_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.study_sites_id_seq OWNER TO postgres;

--
-- TOC entry 5623 (class 0 OID 0)
-- Dependencies: 244
-- Name: study_sites_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.study_sites_id_seq OWNED BY public.study_sites.id;


--
-- TOC entry 247 (class 1259 OID 21397)
-- Name: study_users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.study_users (
    id integer NOT NULL,
    study_id integer NOT NULL,
    user_id integer NOT NULL,
    role character varying(50) DEFAULT 'STUDY_STAFF'::character varying NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.study_users OWNER TO postgres;

--
-- TOC entry 246 (class 1259 OID 21396)
-- Name: study_users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.study_users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.study_users_id_seq OWNER TO postgres;

--
-- TOC entry 5624 (class 0 OID 0)
-- Dependencies: 246
-- Name: study_users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.study_users_id_seq OWNED BY public.study_users.id;


--
-- TOC entry 237 (class 1259 OID 20888)
-- Name: survey_assignments; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.survey_assignments (
    id integer NOT NULL,
    user_id integer NOT NULL,
    survey_id integer NOT NULL,
    assigned_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.survey_assignments OWNER TO postgres;

--
-- TOC entry 236 (class 1259 OID 20887)
-- Name: survey_assignments_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.survey_assignments_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.survey_assignments_id_seq OWNER TO postgres;

--
-- TOC entry 5625 (class 0 OID 0)
-- Dependencies: 236
-- Name: survey_assignments_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.survey_assignments_id_seq OWNED BY public.survey_assignments.id;


--
-- TOC entry 227 (class 1259 OID 20776)
-- Name: survey_sections; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.survey_sections (
    id integer NOT NULL,
    survey_id integer NOT NULL,
    title character varying(255) NOT NULL,
    description text DEFAULT ''::text NOT NULL,
    "position" integer DEFAULT 0 NOT NULL
);


ALTER TABLE public.survey_sections OWNER TO postgres;

--
-- TOC entry 226 (class 1259 OID 20775)
-- Name: survey_sections_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.survey_sections_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.survey_sections_id_seq OWNER TO postgres;

--
-- TOC entry 5626 (class 0 OID 0)
-- Dependencies: 226
-- Name: survey_sections_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.survey_sections_id_seq OWNED BY public.survey_sections.id;


--
-- TOC entry 271 (class 1259 OID 21729)
-- Name: survey_versions; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.survey_versions (
    id integer NOT NULL,
    survey_id integer NOT NULL,
    version_number integer DEFAULT 1 NOT NULL,
    definition_json text DEFAULT '{}'::text NOT NULL,
    status character varying(30) DEFAULT 'PUBLISHED'::character varying NOT NULL,
    published_at timestamp with time zone DEFAULT now(),
    published_by_user_id integer
);


ALTER TABLE public.survey_versions OWNER TO postgres;

--
-- TOC entry 270 (class 1259 OID 21728)
-- Name: survey_versions_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.survey_versions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.survey_versions_id_seq OWNER TO postgres;

--
-- TOC entry 5627 (class 0 OID 0)
-- Dependencies: 270
-- Name: survey_versions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.survey_versions_id_seq OWNED BY public.survey_versions.id;


--
-- TOC entry 220 (class 1259 OID 20708)
-- Name: surveys; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.surveys (
    id integer NOT NULL,
    title character varying(255) NOT NULL,
    description text NOT NULL,
    status character varying(30) NOT NULL,
    anonymous_responses boolean NOT NULL,
    allow_multiple_responses boolean NOT NULL,
    show_progress_bar boolean NOT NULL,
    thank_you_message text NOT NULL,
    public_token character varying(64) NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now(),
    study_id integer,
    is_global_submission boolean DEFAULT false NOT NULL,
    trigger_email_notification boolean DEFAULT false NOT NULL,
    enable_econsent_countersign boolean DEFAULT false NOT NULL,
    require_recaptcha boolean DEFAULT false NOT NULL,
    definition_json text DEFAULT '{}'::text NOT NULL
);


ALTER TABLE public.surveys OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 20707)
-- Name: surveys_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.surveys_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.surveys_id_seq OWNER TO postgres;

--
-- TOC entry 5628 (class 0 OID 0)
-- Dependencies: 219
-- Name: surveys_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.surveys_id_seq OWNED BY public.surveys.id;


--
-- TOC entry 281 (class 1259 OID 21873)
-- Name: tasks; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.tasks (
    id integer NOT NULL,
    study_id integer NOT NULL,
    participant_study_id integer,
    assigned_to_user_id integer,
    title character varying(255) NOT NULL,
    status character varying(30) DEFAULT 'PENDING'::character varying NOT NULL,
    due_date date,
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.tasks OWNER TO postgres;

--
-- TOC entry 280 (class 1259 OID 21872)
-- Name: tasks_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.tasks_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.tasks_id_seq OWNER TO postgres;

--
-- TOC entry 5629 (class 0 OID 0)
-- Dependencies: 280
-- Name: tasks_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.tasks_id_seq OWNED BY public.tasks.id;


--
-- TOC entry 235 (class 1259 OID 20861)
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    id integer NOT NULL,
    email character varying(255) NOT NULL,
    password_hash character varying(255) NOT NULL,
    role character varying(30) DEFAULT 'USER'::character varying NOT NULL,
    is_active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    organization_id integer,
    first_name character varying(100),
    last_name character varying(100),
    phone character varying(50)
);


ALTER TABLE public.users OWNER TO postgres;

--
-- TOC entry 234 (class 1259 OID 20860)
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.users_id_seq OWNER TO postgres;

--
-- TOC entry 5630 (class 0 OID 0)
-- Dependencies: 234
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- TOC entry 5040 (class 2604 OID 20847)
-- Name: audit_logs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs ALTER COLUMN id SET DEFAULT nextval('public.audit_logs_id_seq'::regclass);


--
-- TOC entry 5091 (class 2604 OID 21573)
-- Name: bulk_task_groups id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bulk_task_groups ALTER COLUMN id SET DEFAULT nextval('public.bulk_task_groups_id_seq'::regclass);


--
-- TOC entry 5134 (class 2604 OID 21913)
-- Name: communication_logs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_logs ALTER COLUMN id SET DEFAULT nextval('public.communication_logs_id_seq'::regclass);


--
-- TOC entry 5092 (class 2604 OID 21594)
-- Name: communication_templates id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_templates ALTER COLUMN id SET DEFAULT nextval('public.communication_templates_id_seq'::regclass);


--
-- TOC entry 5070 (class 2604 OID 21429)
-- Name: documents id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.documents ALTER COLUMN id SET DEFAULT nextval('public.documents_id_seq'::regclass);


--
-- TOC entry 5029 (class 2604 OID 20749)
-- Name: logic_rules id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules ALTER COLUMN id SET DEFAULT nextval('public.logic_rules_id_seq'::regclass);


--
-- TOC entry 5050 (class 2604 OID 21313)
-- Name: organizations id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.organizations ALTER COLUMN id SET DEFAULT nextval('public.organizations_id_seq'::regclass);


--
-- TOC entry 5138 (class 2604 OID 21947)
-- Name: participant_consents id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_consents ALTER COLUMN id SET DEFAULT nextval('public.participant_consents_id_seq'::regclass);


--
-- TOC entry 5123 (class 2604 OID 21819)
-- Name: participant_contacts id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_contacts ALTER COLUMN id SET DEFAULT nextval('public.participant_contacts_id_seq'::regclass);


--
-- TOC entry 5129 (class 2604 OID 21850)
-- Name: participant_events id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_events ALTER COLUMN id SET DEFAULT nextval('public.participant_events_id_seq'::regclass);


--
-- TOC entry 5072 (class 2604 OID 21445)
-- Name: participant_statuses id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_statuses ALTER COLUMN id SET DEFAULT nextval('public.participant_statuses_id_seq'::regclass);


--
-- TOC entry 5109 (class 2604 OID 21678)
-- Name: participant_studies id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies ALTER COLUMN id SET DEFAULT nextval('public.participant_studies_id_seq'::regclass);


--
-- TOC entry 5120 (class 2604 OID 21784)
-- Name: participant_variable_values id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_variable_values ALTER COLUMN id SET DEFAULT nextval('public.participant_variable_values_id_seq'::regclass);


--
-- TOC entry 5104 (class 2604 OID 21657)
-- Name: participants id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participants ALTER COLUMN id SET DEFAULT nextval('public.participants_id_seq'::regclass);


--
-- TOC entry 5118 (class 2604 OID 21763)
-- Name: question_options id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_options ALTER COLUMN id SET DEFAULT nextval('public.question_options_id_seq'::regclass);


--
-- TOC entry 5028 (class 2604 OID 20728)
-- Name: questions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions ALTER COLUMN id SET DEFAULT nextval('public.questions_id_seq'::regclass);


--
-- TOC entry 5096 (class 2604 OID 21623)
-- Name: report_definitions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.report_definitions ALTER COLUMN id SET DEFAULT nextval('public.report_definitions_id_seq'::regclass);


--
-- TOC entry 5038 (class 2604 OID 20821)
-- Name: response_answers id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers ALTER COLUMN id SET DEFAULT nextval('public.response_answers_id_seq'::regclass);


--
-- TOC entry 5034 (class 2604 OID 20801)
-- Name: responses id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses ALTER COLUMN id SET DEFAULT nextval('public.responses_id_seq'::regclass);


--
-- TOC entry 5053 (class 2604 OID 21327)
-- Name: sites id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sites ALTER COLUMN id SET DEFAULT nextval('public.sites_id_seq'::regclass);


--
-- TOC entry 5057 (class 2604 OID 21350)
-- Name: studies id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.studies ALTER COLUMN id SET DEFAULT nextval('public.studies_id_seq'::regclass);


--
-- TOC entry 5086 (class 2604 OID 21526)
-- Name: study_contact_relationships id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_contact_relationships ALTER COLUMN id SET DEFAULT nextval('public.study_contact_relationships_id_seq'::regclass);


--
-- TOC entry 5077 (class 2604 OID 21473)
-- Name: study_custom_variables id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_custom_variables ALTER COLUMN id SET DEFAULT nextval('public.study_custom_variables_id_seq'::regclass);


--
-- TOC entry 5088 (class 2604 OID 21546)
-- Name: study_events id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_events ALTER COLUMN id SET DEFAULT nextval('public.study_events_id_seq'::regclass);


--
-- TOC entry 5084 (class 2604 OID 21507)
-- Name: study_recruitment_criteria id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_recruitment_criteria ALTER COLUMN id SET DEFAULT nextval('public.study_recruitment_criteria_id_seq'::regclass);


--
-- TOC entry 5064 (class 2604 OID 21374)
-- Name: study_sites id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_sites ALTER COLUMN id SET DEFAULT nextval('public.study_sites_id_seq'::regclass);


--
-- TOC entry 5066 (class 2604 OID 21400)
-- Name: study_users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_users ALTER COLUMN id SET DEFAULT nextval('public.study_users_id_seq'::regclass);


--
-- TOC entry 5048 (class 2604 OID 20891)
-- Name: survey_assignments id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments ALTER COLUMN id SET DEFAULT nextval('public.survey_assignments_id_seq'::regclass);


--
-- TOC entry 5031 (class 2604 OID 20779)
-- Name: survey_sections id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_sections ALTER COLUMN id SET DEFAULT nextval('public.survey_sections_id_seq'::regclass);


--
-- TOC entry 5113 (class 2604 OID 21732)
-- Name: survey_versions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_versions ALTER COLUMN id SET DEFAULT nextval('public.survey_versions_id_seq'::regclass);


--
-- TOC entry 5020 (class 2604 OID 20711)
-- Name: surveys id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys ALTER COLUMN id SET DEFAULT nextval('public.surveys_id_seq'::regclass);


--
-- TOC entry 5131 (class 2604 OID 21876)
-- Name: tasks id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tasks ALTER COLUMN id SET DEFAULT nextval('public.tasks_id_seq'::regclass);


--
-- TOC entry 5044 (class 2604 OID 20864)
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- TOC entry 5532 (class 0 OID 20763)
-- Dependencies: 225
-- Data for Name: alembic_version; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.alembic_version (version_num) FROM stdin;
0006_enrollnow_core_schema
\.


--
-- TOC entry 5540 (class 0 OID 20844)
-- Dependencies: 233
-- Data for Name: audit_logs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.audit_logs (id, survey_id, action, created_at, study_id, actor_user_id, entity_type, entity_id, correlation_id, ip_address, details_json) FROM stdin;
15	3	created	2026-08-18 23:54:01.810857+05:30	\N	\N	SURVEY	\N	\N	\N	{}
16	3	published	2026-08-18 23:54:01.993116+05:30	\N	\N	SURVEY	\N	\N	\N	{}
17	3	updated	2026-08-18 23:57:56.524769+05:30	\N	\N	SURVEY	\N	\N	\N	{}
18	3	published	2026-08-18 23:57:56.770418+05:30	\N	\N	SURVEY	\N	\N	\N	{}
19	4	created	2026-08-19 00:14:42.27973+05:30	\N	\N	SURVEY	\N	\N	\N	{}
20	5	created	2026-08-19 00:14:46.135134+05:30	\N	\N	SURVEY	\N	\N	\N	{}
21	5	updated	2026-08-19 11:30:53.606115+05:30	\N	\N	SURVEY	\N	\N	\N	{}
22	5	published	2026-08-19 11:30:53.874108+05:30	\N	\N	SURVEY	\N	\N	\N	{}
\.


--
-- TOC entry 5568 (class 0 OID 21570)
-- Dependencies: 261
-- Data for Name: bulk_task_groups; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.bulk_task_groups (id, study_id, name, trigger_event_id) FROM stdin;
\.


--
-- TOC entry 5590 (class 0 OID 21910)
-- Dependencies: 283
-- Data for Name: communication_logs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.communication_logs (id, study_id, participant_id, template_id, recipient_address, channel, status, sent_at) FROM stdin;
\.


--
-- TOC entry 5570 (class 0 OID 21591)
-- Dependencies: 263
-- Data for Name: communication_templates; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.communication_templates (id, study_id, name, channel, subject, body_template, trigger_event_id, days_after_event) FROM stdin;
\.


--
-- TOC entry 5556 (class 0 OID 21426)
-- Dependencies: 249
-- Data for Name: documents; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.documents (id, file_name, storage_key, content_type, file_size_bytes, checksum_sha256, created_at) FROM stdin;
\.


--
-- TOC entry 5531 (class 0 OID 20746)
-- Dependencies: 224
-- Data for Name: logic_rules; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.logic_rules (id, survey_id, if_question_id, condition, value, then_question_id, then_action, then_status_id) FROM stdin;
7	3	89	is	Less than 1 year	91	SHOW_QUESTION	\N
8	3	89	is	1-5 years	92	SHOW_QUESTION	\N
9	3	89	is	6-10 years	92	SHOW_QUESTION	\N
10	3	89	is	More than 10 years	95	SHOW_QUESTION	\N
11	3	90	is	Vaping products	93	SHOW_QUESTION	\N
12	5	105	is	Poor	106	SHOW_QUESTION	\N
13	5	105	is	Average	106	SHOW_QUESTION	\N
\.


--
-- TOC entry 5546 (class 0 OID 21310)
-- Dependencies: 239
-- Data for Name: organizations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.organizations (id, name, code, is_active, created_at) FROM stdin;
\.


--
-- TOC entry 5592 (class 0 OID 21944)
-- Dependencies: 285
-- Data for Name: participant_consents; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participant_consents (id, participant_study_id, survey_id, signature_data, signed_at, counter_signed_by_user_id, counter_signed_at, pdf_document_id) FROM stdin;
\.


--
-- TOC entry 5584 (class 0 OID 21816)
-- Dependencies: 277
-- Data for Name: participant_contacts; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participant_contacts (id, participant_study_id, contacted_by_user_id, contact_type, contact_datetime, method, spoke_to, regarding, outcome, comments, status, created_at) FROM stdin;
\.


--
-- TOC entry 5586 (class 0 OID 21847)
-- Dependencies: 279
-- Data for Name: participant_events; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participant_events (id, participant_study_id, study_event_id, scheduled_at, status, completed_at) FROM stdin;
\.


--
-- TOC entry 5558 (class 0 OID 21442)
-- Dependencies: 251
-- Data for Name: participant_statuses; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participant_statuses (id, study_id, name, category, is_active_in_study, is_default, display_order) FROM stdin;
\.


--
-- TOC entry 5576 (class 0 OID 21675)
-- Dependencies: 269
-- Data for Name: participant_studies; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participant_studies (id, participant_id, study_id, site_id, study_participant_id, stage, status_id, recruitment_source, enrolled_at, withdrawn_at, created_at, updated_at) FROM stdin;
\.


--
-- TOC entry 5582 (class 0 OID 21781)
-- Dependencies: 275
-- Data for Name: participant_variable_values; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participant_variable_values (id, participant_study_id, custom_variable_id, response_id, value, updated_at) FROM stdin;
\.


--
-- TOC entry 5574 (class 0 OID 21654)
-- Dependencies: 267
-- Data for Name: participants; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.participants (id, first_name, last_name, email, phone, date_of_birth, sex_gender, ethnicity, race, contact_preference, availability_status, created_at, updated_at) FROM stdin;
\.


--
-- TOC entry 5580 (class 0 OID 21760)
-- Dependencies: 273
-- Data for Name: question_options; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.question_options (id, question_id, label, value, "position") FROM stdin;
\.


--
-- TOC entry 5529 (class 0 OID 20725)
-- Dependencies: 222
-- Data for Name: questions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.questions (id, survey_id, "position", type, text, required, options_json, custom_variable_id) FROM stdin;
87	3	0	Short Text	Whats your Name?	t	[""]	\N
88	3	1	Date	What is your age?	t	[]	\N
89	3	2	Single Choice	How long have you been smoking?	t	["Less than 1 year", "1-5 years", "6-10 years", "More than 10 years"]	\N
90	3	3	Multiple Choice	What type of tobacco products do you currently use?	t	["Cigarettes", "Cigars", "Pipe tobacco", "Vaping products", "Other"]	\N
91	3	4	Rating	On a scale of 1 to 10, how important is it for you to quit smoking?	t	[]	\N
92	3	5	Yes / No	Have you tried to quit smoking in the past?	t	[]	\N
93	3	6	Dropdown	If yes, what methods have you tried to quit smoking?	t	["Nicotine patches", "Prescription medications", "Support groups", "Cold turkey", "Other"]	\N
94	3	7	Short Text	How many cigarettes do you smoke per day?	t	[]	\N
95	3	8	Paragraph	Please describe any challenges you've faced while trying to quit smoking.	f	[]	\N
96	3	9	Date	When did you start using tobacco products?	t	[]	\N
97	3	10	Net Promoter Score	On a scale of 0 to 10, how likely are you to recommend smoking cessation programs to a friend?	t	[]	\N
98	4	0	Rating	How satisfied are you with your overall experience?	t	[]	\N
99	4	1	Dropdown	Which part of the experience stood out most?	f	["Service quality", "Communication", "Speed", "Value"]	\N
100	4	2	Paragraph	What could we improve?	f	[]	\N
104	5	0	Rating	How would you rate the quality of care you received?	t	[]	\N
105	5	1	Dropdown	How would you rate the wait time?	t	["Excellent", "Good", "Average", "Poor"]	\N
106	5	2	Paragraph	What would improve your next visit?	f	[]	\N
\.


--
-- TOC entry 5572 (class 0 OID 21620)
-- Dependencies: 265
-- Data for Name: report_definitions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.report_definitions (id, study_id, created_by_user_id, name, measure, dimensions_json, filters_json, sort_json, is_pivot, created_at, updated_at) FROM stdin;
\.


--
-- TOC entry 5538 (class 0 OID 20818)
-- Dependencies: 231
-- Data for Name: response_answers; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.response_answers (id, response_id, question_id, value) FROM stdin;
1	1	87	"Sueel"
2	1	88	"1985-11-11"
3	1	89	"1-5 years"
4	1	90	["Cigarettes", "Pipe tobacco"]
5	1	94	"4"
6	1	96	"2000-11-11"
7	1	97	"4"
8	2	104	"5"
9	2	105	"Good"
10	3	104	"8"
11	3	105	"Excellent"
\.


--
-- TOC entry 5536 (class 0 OID 20798)
-- Dependencies: 229
-- Data for Name: responses; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.responses (id, survey_id, status, session_token, started_at, completed_at, user_id, survey_version_id, study_id, participant_id, participant_study_id, submission_type) FROM stdin;
1	3	COMPLETED	2	2026-08-19 00:13:05.298105+05:30	2026-08-19 00:13:05.357262+05:30	2	\N	\N	\N	\N	EXTERNAL
2	5	COMPLETED	2	2026-08-19 11:31:57.130207+05:30	2026-08-19 11:31:57.140245+05:30	2	\N	\N	\N	\N	EXTERNAL
3	5	COMPLETED	5	2026-08-19 12:29:43.222276+05:30	2026-08-19 12:29:43.229569+05:30	5	\N	\N	\N	\N	EXTERNAL
\.


--
-- TOC entry 5548 (class 0 OID 21324)
-- Dependencies: 241
-- Data for Name: sites; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.sites (id, organization_id, name, code, time_zone, is_active, created_at) FROM stdin;
\.


--
-- TOC entry 5550 (class 0 OID 21347)
-- Dependencies: 243
-- Data for Name: studies; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.studies (id, short_name, full_name, irb_number, description, header_url, header_url_label, status, target_sample_size, recruitment_start_date, recruitment_end_date, multi_study_participation_allowed, calendar_type, created_at, updated_at) FROM stdin;
\.


--
-- TOC entry 5564 (class 0 OID 21523)
-- Dependencies: 257
-- Data for Name: study_contact_relationships; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.study_contact_relationships (id, study_id, name, is_default) FROM stdin;
\.


--
-- TOC entry 5560 (class 0 OID 21470)
-- Dependencies: 253
-- Data for Name: study_custom_variables; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.study_custom_variables (id, study_id, name, data_type, is_global, is_consent, is_blind, options_json, description) FROM stdin;
\.


--
-- TOC entry 5566 (class 0 OID 21543)
-- Dependencies: 259
-- Data for Name: study_events; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.study_events (id, study_id, title, duration_minutes, relative_to_event_id, display_order) FROM stdin;
\.


--
-- TOC entry 5562 (class 0 OID 21504)
-- Dependencies: 255
-- Data for Name: study_recruitment_criteria; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.study_recruitment_criteria (id, study_id, criterion_type, name, sample_size, min_age, max_age) FROM stdin;
\.


--
-- TOC entry 5552 (class 0 OID 21371)
-- Dependencies: 245
-- Data for Name: study_sites; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.study_sites (id, study_id, site_id, status) FROM stdin;
\.


--
-- TOC entry 5554 (class 0 OID 21397)
-- Dependencies: 247
-- Data for Name: study_users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.study_users (id, study_id, user_id, role, is_active, created_at) FROM stdin;
\.


--
-- TOC entry 5544 (class 0 OID 20888)
-- Dependencies: 237
-- Data for Name: survey_assignments; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.survey_assignments (id, user_id, survey_id, assigned_at) FROM stdin;
1	5	5	2026-08-19 12:28:34.451752+05:30
2	5	3	2026-08-19 12:28:37.389626+05:30
\.


--
-- TOC entry 5534 (class 0 OID 20776)
-- Dependencies: 227
-- Data for Name: survey_sections; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.survey_sections (id, survey_id, title, description, "position") FROM stdin;
\.


--
-- TOC entry 5578 (class 0 OID 21729)
-- Dependencies: 271
-- Data for Name: survey_versions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.survey_versions (id, survey_id, version_number, definition_json, status, published_at, published_by_user_id) FROM stdin;
\.


--
-- TOC entry 5527 (class 0 OID 20708)
-- Dependencies: 220
-- Data for Name: surveys; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.surveys (id, title, description, status, anonymous_responses, allow_multiple_responses, show_progress_bar, thank_you_message, public_token, created_at, updated_at, study_id, is_global_submission, trigger_email_notification, enable_econsent_countersign, require_recaptcha, definition_json) FROM stdin;
3	Clinical Research Survey for Smoker Patients	This survey aims to gather information about the experiences, behaviors, and attitudes of patients who smoke. Your responses will help us improve clinical research and tailor interventions for smoking cessation.	PUBLISHED	t	f	t	Thank you for your valuable feedback!	u62xExW8tMpcbjjNOoVR_cQeLpTi04Rb-JzmGhjJYG4	2026-08-18 23:54:01.810857+05:30	2026-08-18 23:54:01.993116+05:30	\N	f	f	f	f	{}
4	Customer Satisfaction	Measure satisfaction, service quality, and improvement opportunities.	DRAFT	t	f	t	Thank you for your valuable feedback!	frCUG2C2DDBq2hhvPhCN5NSjjO3fevCHZDtYtsMN05U	2026-08-19 00:14:42.27973+05:30	2026-08-19 00:14:42.27973+05:30	\N	f	f	f	f	{}
5	Patient Satisfaction	Capture feedback on care, communication, wait time, and follow-up.	PUBLISHED	t	f	t	Thank you for your valuable feedback!	97_Jb5k8QsHqbhSIMo-ZMGWNonNeUs2P4CWOYNTynIc	2026-08-19 00:14:46.135134+05:30	2026-08-19 11:30:53.606115+05:30	\N	f	f	f	f	{}
\.


--
-- TOC entry 5588 (class 0 OID 21873)
-- Dependencies: 281
-- Data for Name: tasks; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.tasks (id, study_id, participant_study_id, assigned_to_user_id, title, status, due_date, created_at) FROM stdin;
\.


--
-- TOC entry 5542 (class 0 OID 20861)
-- Dependencies: 235
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, email, password_hash, role, is_active, created_at, organization_id, first_name, last_name, phone) FROM stdin;
1	admin@example.com	$argon2id$v=19$m=65536,t=3,p=4$r9SxEmWrPZBnBUo6L2d5ng$9fKkY1FezMvOKx6R+ptFn2HNOVflf/EGWLz07s3wlXY	ADMIN	t	2026-08-18 22:24:51.553238+05:30	\N	\N	\N	\N
2	respondent@example.com	$argon2id$v=19$m=65536,t=3,p=4$r9SxEmWrPZBnBUo6L2d5ng$9fKkY1FezMvOKx6R+ptFn2HNOVflf/EGWLz07s3wlXY	USER	t	2026-08-18 22:25:13.785307+05:30	\N	\N	\N	\N
3	test_user_unique_1234567@example.com	$argon2id$v=19$m=65536,t=3,p=4$AZKKuESzj8+CPeHnF7x1Lg$lZzJ+i3DaztAR6pV1stwS46Fxu9lhE7oDtWEukuHbDc	USER	t	2026-08-19 11:48:52.340173+05:30	\N	\N	\N	\N
4	test_user_unique_7654321@example.com	$argon2id$v=19$m=65536,t=3,p=4$W69v54BIivhaXIIf/cT19Q$izoTjyx8faj3DdCJnK0nPH4NnUr2fL6r7kaPKkmDeoM	USER	t	2026-08-19 11:48:57.006841+05:30	\N	\N	\N	\N
5	suneelkumar@test.com	$argon2id$v=19$m=65536,t=3,p=4$Hk5oZcviEUvBilt7REDSjQ$5Q8o35381vrzHa00rNmAa4elWPnWmuzl0tUA6RDjY/w	USER	t	2026-08-19 12:28:02.91752+05:30	\N	\N	\N	\N
\.


--
-- TOC entry 5631 (class 0 OID 0)
-- Dependencies: 232
-- Name: audit_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.audit_logs_id_seq', 22, true);


--
-- TOC entry 5632 (class 0 OID 0)
-- Dependencies: 260
-- Name: bulk_task_groups_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.bulk_task_groups_id_seq', 1, false);


--
-- TOC entry 5633 (class 0 OID 0)
-- Dependencies: 282
-- Name: communication_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.communication_logs_id_seq', 1, false);


--
-- TOC entry 5634 (class 0 OID 0)
-- Dependencies: 262
-- Name: communication_templates_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.communication_templates_id_seq', 1, false);


--
-- TOC entry 5635 (class 0 OID 0)
-- Dependencies: 248
-- Name: documents_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.documents_id_seq', 1, false);


--
-- TOC entry 5636 (class 0 OID 0)
-- Dependencies: 223
-- Name: logic_rules_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.logic_rules_id_seq', 13, true);


--
-- TOC entry 5637 (class 0 OID 0)
-- Dependencies: 238
-- Name: organizations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.organizations_id_seq', 1, false);


--
-- TOC entry 5638 (class 0 OID 0)
-- Dependencies: 284
-- Name: participant_consents_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participant_consents_id_seq', 1, false);


--
-- TOC entry 5639 (class 0 OID 0)
-- Dependencies: 276
-- Name: participant_contacts_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participant_contacts_id_seq', 1, false);


--
-- TOC entry 5640 (class 0 OID 0)
-- Dependencies: 278
-- Name: participant_events_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participant_events_id_seq', 1, false);


--
-- TOC entry 5641 (class 0 OID 0)
-- Dependencies: 250
-- Name: participant_statuses_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participant_statuses_id_seq', 1, false);


--
-- TOC entry 5642 (class 0 OID 0)
-- Dependencies: 268
-- Name: participant_studies_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participant_studies_id_seq', 1, false);


--
-- TOC entry 5643 (class 0 OID 0)
-- Dependencies: 274
-- Name: participant_variable_values_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participant_variable_values_id_seq', 1, false);


--
-- TOC entry 5644 (class 0 OID 0)
-- Dependencies: 266
-- Name: participants_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.participants_id_seq', 1, false);


--
-- TOC entry 5645 (class 0 OID 0)
-- Dependencies: 272
-- Name: question_options_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.question_options_id_seq', 1, false);


--
-- TOC entry 5646 (class 0 OID 0)
-- Dependencies: 221
-- Name: questions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.questions_id_seq', 106, true);


--
-- TOC entry 5647 (class 0 OID 0)
-- Dependencies: 264
-- Name: report_definitions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.report_definitions_id_seq', 1, false);


--
-- TOC entry 5648 (class 0 OID 0)
-- Dependencies: 230
-- Name: response_answers_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.response_answers_id_seq', 11, true);


--
-- TOC entry 5649 (class 0 OID 0)
-- Dependencies: 228
-- Name: responses_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.responses_id_seq', 3, true);


--
-- TOC entry 5650 (class 0 OID 0)
-- Dependencies: 240
-- Name: sites_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.sites_id_seq', 1, false);


--
-- TOC entry 5651 (class 0 OID 0)
-- Dependencies: 242
-- Name: studies_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.studies_id_seq', 1, false);


--
-- TOC entry 5652 (class 0 OID 0)
-- Dependencies: 256
-- Name: study_contact_relationships_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.study_contact_relationships_id_seq', 1, false);


--
-- TOC entry 5653 (class 0 OID 0)
-- Dependencies: 252
-- Name: study_custom_variables_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.study_custom_variables_id_seq', 1, false);


--
-- TOC entry 5654 (class 0 OID 0)
-- Dependencies: 258
-- Name: study_events_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.study_events_id_seq', 1, false);


--
-- TOC entry 5655 (class 0 OID 0)
-- Dependencies: 254
-- Name: study_recruitment_criteria_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.study_recruitment_criteria_id_seq', 1, false);


--
-- TOC entry 5656 (class 0 OID 0)
-- Dependencies: 244
-- Name: study_sites_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.study_sites_id_seq', 1, false);


--
-- TOC entry 5657 (class 0 OID 0)
-- Dependencies: 246
-- Name: study_users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.study_users_id_seq', 1, false);


--
-- TOC entry 5658 (class 0 OID 0)
-- Dependencies: 236
-- Name: survey_assignments_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.survey_assignments_id_seq', 2, true);


--
-- TOC entry 5659 (class 0 OID 0)
-- Dependencies: 226
-- Name: survey_sections_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.survey_sections_id_seq', 1, false);


--
-- TOC entry 5660 (class 0 OID 0)
-- Dependencies: 270
-- Name: survey_versions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.survey_versions_id_seq', 1, false);


--
-- TOC entry 5661 (class 0 OID 0)
-- Dependencies: 219
-- Name: surveys_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.surveys_id_seq', 5, true);


--
-- TOC entry 5662 (class 0 OID 0)
-- Dependencies: 280
-- Name: tasks_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.tasks_id_seq', 1, false);


--
-- TOC entry 5663 (class 0 OID 0)
-- Dependencies: 234
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 5, true);


--
-- TOC entry 5153 (class 2606 OID 20768)
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- TOC entry 5172 (class 2606 OID 20853)
-- Name: audit_logs audit_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT audit_logs_pkey PRIMARY KEY (id);


--
-- TOC entry 5249 (class 2606 OID 21578)
-- Name: bulk_task_groups bulk_task_groups_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bulk_task_groups
    ADD CONSTRAINT bulk_task_groups_pkey PRIMARY KEY (id);


--
-- TOC entry 5305 (class 2606 OID 21924)
-- Name: communication_logs communication_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_logs
    ADD CONSTRAINT communication_logs_pkey PRIMARY KEY (id);


--
-- TOC entry 5252 (class 2606 OID 21607)
-- Name: communication_templates communication_templates_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_templates
    ADD CONSTRAINT communication_templates_pkey PRIMARY KEY (id);


--
-- TOC entry 5219 (class 2606 OID 21439)
-- Name: documents documents_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.documents
    ADD CONSTRAINT documents_pkey PRIMARY KEY (id);


--
-- TOC entry 5151 (class 2606 OID 20757)
-- Name: logic_rules logic_rules_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT logic_rules_pkey PRIMARY KEY (id);


--
-- TOC entry 5196 (class 2606 OID 21321)
-- Name: organizations organizations_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.organizations
    ADD CONSTRAINT organizations_pkey PRIMARY KEY (id);


--
-- TOC entry 5312 (class 2606 OID 21956)
-- Name: participant_consents participant_consents_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_consents
    ADD CONSTRAINT participant_consents_pkey PRIMARY KEY (id);


--
-- TOC entry 5292 (class 2606 OID 21833)
-- Name: participant_contacts participant_contacts_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_contacts
    ADD CONSTRAINT participant_contacts_pkey PRIMARY KEY (id);


--
-- TOC entry 5297 (class 2606 OID 21858)
-- Name: participant_events participant_events_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_events
    ADD CONSTRAINT participant_events_pkey PRIMARY KEY (id);


--
-- TOC entry 5223 (class 2606 OID 21458)
-- Name: participant_statuses participant_statuses_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_statuses
    ADD CONSTRAINT participant_statuses_pkey PRIMARY KEY (id);


--
-- TOC entry 5269 (class 2606 OID 21688)
-- Name: participant_studies participant_studies_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT participant_studies_pkey PRIMARY KEY (id);


--
-- TOC entry 5286 (class 2606 OID 21794)
-- Name: participant_variable_values participant_variable_values_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_variable_values
    ADD CONSTRAINT participant_variable_values_pkey PRIMARY KEY (id);


--
-- TOC entry 5262 (class 2606 OID 21669)
-- Name: participants participants_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participants
    ADD CONSTRAINT participants_pkey PRIMARY KEY (id);


--
-- TOC entry 5281 (class 2606 OID 21773)
-- Name: question_options question_options_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_options
    ADD CONSTRAINT question_options_pkey PRIMARY KEY (id);


--
-- TOC entry 5148 (class 2606 OID 20739)
-- Name: questions questions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions
    ADD CONSTRAINT questions_pkey PRIMARY KEY (id);


--
-- TOC entry 5256 (class 2606 OID 21641)
-- Name: report_definitions report_definitions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.report_definitions
    ADD CONSTRAINT report_definitions_pkey PRIMARY KEY (id);


--
-- TOC entry 5170 (class 2606 OID 20830)
-- Name: response_answers response_answers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers
    ADD CONSTRAINT response_answers_pkey PRIMARY KEY (id);


--
-- TOC entry 5166 (class 2606 OID 20808)
-- Name: responses responses_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT responses_pkey PRIMARY KEY (id);


--
-- TOC entry 5200 (class 2606 OID 21338)
-- Name: sites sites_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sites
    ADD CONSTRAINT sites_pkey PRIMARY KEY (id);


--
-- TOC entry 5205 (class 2606 OID 21366)
-- Name: studies studies_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.studies
    ADD CONSTRAINT studies_pkey PRIMARY KEY (id);


--
-- TOC entry 5240 (class 2606 OID 21533)
-- Name: study_contact_relationships study_contact_relationships_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_contact_relationships
    ADD CONSTRAINT study_contact_relationships_pkey PRIMARY KEY (id);


--
-- TOC entry 5230 (class 2606 OID 21492)
-- Name: study_custom_variables study_custom_variables_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_custom_variables
    ADD CONSTRAINT study_custom_variables_pkey PRIMARY KEY (id);


--
-- TOC entry 5245 (class 2606 OID 21555)
-- Name: study_events study_events_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_events
    ADD CONSTRAINT study_events_pkey PRIMARY KEY (id);


--
-- TOC entry 5237 (class 2606 OID 21515)
-- Name: study_recruitment_criteria study_recruitment_criteria_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_recruitment_criteria
    ADD CONSTRAINT study_recruitment_criteria_pkey PRIMARY KEY (id);


--
-- TOC entry 5209 (class 2606 OID 21381)
-- Name: study_sites study_sites_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_sites
    ADD CONSTRAINT study_sites_pkey PRIMARY KEY (id);


--
-- TOC entry 5215 (class 2606 OID 21410)
-- Name: study_users study_users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_users
    ADD CONSTRAINT study_users_pkey PRIMARY KEY (id);


--
-- TOC entry 5191 (class 2606 OID 20897)
-- Name: survey_assignments survey_assignments_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT survey_assignments_pkey PRIMARY KEY (id);


--
-- TOC entry 5156 (class 2606 OID 20790)
-- Name: survey_sections survey_sections_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_sections
    ADD CONSTRAINT survey_sections_pkey PRIMARY KEY (id);


--
-- TOC entry 5276 (class 2606 OID 21745)
-- Name: survey_versions survey_versions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_versions
    ADD CONSTRAINT survey_versions_pkey PRIMARY KEY (id);


--
-- TOC entry 5143 (class 2606 OID 20723)
-- Name: surveys surveys_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys
    ADD CONSTRAINT surveys_pkey PRIMARY KEY (id);


--
-- TOC entry 5303 (class 2606 OID 21884)
-- Name: tasks tasks_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tasks
    ADD CONSTRAINT tasks_pkey PRIMARY KEY (id);


--
-- TOC entry 5288 (class 2606 OID 21796)
-- Name: participant_variable_values uq_part_var_study_variable; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_variable_values
    ADD CONSTRAINT uq_part_var_study_variable UNIQUE (participant_study_id, custom_variable_id);


--
-- TOC entry 5225 (class 2606 OID 21462)
-- Name: participant_statuses uq_participant_statuses_id_study; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_statuses
    ADD CONSTRAINT uq_participant_statuses_id_study UNIQUE (id, study_id);


--
-- TOC entry 5227 (class 2606 OID 21460)
-- Name: participant_statuses uq_participant_statuses_study_name; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_statuses
    ADD CONSTRAINT uq_participant_statuses_study_name UNIQUE (study_id, name);


--
-- TOC entry 5271 (class 2606 OID 21692)
-- Name: participant_studies uq_participant_studies_id_study; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT uq_participant_studies_id_study UNIQUE (id, study_id);


--
-- TOC entry 5273 (class 2606 OID 21690)
-- Name: participant_studies uq_participant_studies_study_participant; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT uq_participant_studies_study_participant UNIQUE (study_id, participant_id);


--
-- TOC entry 5242 (class 2606 OID 21535)
-- Name: study_contact_relationships uq_study_contact_relationships_study_name; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_contact_relationships
    ADD CONSTRAINT uq_study_contact_relationships_study_name UNIQUE (study_id, name);


--
-- TOC entry 5232 (class 2606 OID 21496)
-- Name: study_custom_variables uq_study_custom_variables_id_study; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_custom_variables
    ADD CONSTRAINT uq_study_custom_variables_id_study UNIQUE (id, study_id);


--
-- TOC entry 5234 (class 2606 OID 21494)
-- Name: study_custom_variables uq_study_custom_variables_study_name; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_custom_variables
    ADD CONSTRAINT uq_study_custom_variables_study_name UNIQUE (study_id, name);


--
-- TOC entry 5247 (class 2606 OID 21557)
-- Name: study_events uq_study_events_id_study; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_events
    ADD CONSTRAINT uq_study_events_id_study UNIQUE (id, study_id);


--
-- TOC entry 5211 (class 2606 OID 21383)
-- Name: study_sites uq_study_sites_study_site; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_sites
    ADD CONSTRAINT uq_study_sites_study_site UNIQUE (study_id, site_id);


--
-- TOC entry 5217 (class 2606 OID 21412)
-- Name: study_users uq_study_users_study_user; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_users
    ADD CONSTRAINT uq_study_users_study_user UNIQUE (study_id, user_id);


--
-- TOC entry 5193 (class 2606 OID 20899)
-- Name: survey_assignments uq_survey_assignments_user_survey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT uq_survey_assignments_user_survey UNIQUE (user_id, survey_id);


--
-- TOC entry 5278 (class 2606 OID 21747)
-- Name: survey_versions uq_survey_versions_survey_version; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_versions
    ADD CONSTRAINT uq_survey_versions_survey_version UNIQUE (survey_id, version_number);


--
-- TOC entry 5145 (class 2606 OID 20771)
-- Name: surveys uq_surveys_public_token; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys
    ADD CONSTRAINT uq_surveys_public_token UNIQUE (public_token);


--
-- TOC entry 5185 (class 2606 OID 20878)
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- TOC entry 5187 (class 2606 OID 20876)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- TOC entry 5173 (class 1259 OID 22069)
-- Name: ix_audit_logs_action; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_action ON public.audit_logs USING btree (action);


--
-- TOC entry 5174 (class 1259 OID 22068)
-- Name: ix_audit_logs_actor_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_actor_user_id ON public.audit_logs USING btree (actor_user_id);


--
-- TOC entry 5175 (class 1259 OID 22072)
-- Name: ix_audit_logs_correlation_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_correlation_id ON public.audit_logs USING btree (correlation_id);


--
-- TOC entry 5176 (class 1259 OID 22073)
-- Name: ix_audit_logs_created_at; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_created_at ON public.audit_logs USING btree (created_at);


--
-- TOC entry 5177 (class 1259 OID 22071)
-- Name: ix_audit_logs_entity_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_entity_id ON public.audit_logs USING btree (entity_id);


--
-- TOC entry 5178 (class 1259 OID 22070)
-- Name: ix_audit_logs_entity_type; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_entity_type ON public.audit_logs USING btree (entity_type);


--
-- TOC entry 5179 (class 1259 OID 22067)
-- Name: ix_audit_logs_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_study_id ON public.audit_logs USING btree (study_id);


--
-- TOC entry 5180 (class 1259 OID 20859)
-- Name: ix_audit_logs_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_survey_id ON public.audit_logs USING btree (survey_id);


--
-- TOC entry 5250 (class 1259 OID 21589)
-- Name: ix_bulk_task_groups_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_bulk_task_groups_study_id ON public.bulk_task_groups USING btree (study_id);


--
-- TOC entry 5306 (class 1259 OID 21941)
-- Name: ix_communication_logs_participant_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_communication_logs_participant_id ON public.communication_logs USING btree (participant_id);


--
-- TOC entry 5307 (class 1259 OID 21942)
-- Name: ix_communication_logs_sent_at; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_communication_logs_sent_at ON public.communication_logs USING btree (sent_at);


--
-- TOC entry 5308 (class 1259 OID 21940)
-- Name: ix_communication_logs_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_communication_logs_study_id ON public.communication_logs USING btree (study_id);


--
-- TOC entry 5253 (class 1259 OID 21618)
-- Name: ix_communication_templates_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_communication_templates_study_id ON public.communication_templates USING btree (study_id);


--
-- TOC entry 5220 (class 1259 OID 21440)
-- Name: ix_documents_storage_key; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_documents_storage_key ON public.documents USING btree (storage_key);


--
-- TOC entry 5149 (class 1259 OID 22024)
-- Name: ix_logic_rules_if_question_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_logic_rules_if_question_id ON public.logic_rules USING btree (if_question_id);


--
-- TOC entry 5194 (class 1259 OID 21322)
-- Name: ix_organizations_code; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_organizations_code ON public.organizations USING btree (code);


--
-- TOC entry 5309 (class 1259 OID 21977)
-- Name: ix_participant_consents_part_study; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_consents_part_study ON public.participant_consents USING btree (participant_study_id);


--
-- TOC entry 5310 (class 1259 OID 21978)
-- Name: ix_participant_consents_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_consents_survey_id ON public.participant_consents USING btree (survey_id);


--
-- TOC entry 5289 (class 1259 OID 21844)
-- Name: ix_participant_contacts_part_study; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_contacts_part_study ON public.participant_contacts USING btree (participant_study_id);


--
-- TOC entry 5290 (class 1259 OID 21845)
-- Name: ix_participant_contacts_user; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_contacts_user ON public.participant_contacts USING btree (contacted_by_user_id);


--
-- TOC entry 5293 (class 1259 OID 21869)
-- Name: ix_participant_events_part_study; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_events_part_study ON public.participant_events USING btree (participant_study_id);


--
-- TOC entry 5294 (class 1259 OID 21871)
-- Name: ix_participant_events_scheduled_at; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_events_scheduled_at ON public.participant_events USING btree (scheduled_at);


--
-- TOC entry 5295 (class 1259 OID 21870)
-- Name: ix_participant_events_study_event; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_events_study_event ON public.participant_events USING btree (study_event_id);


--
-- TOC entry 5221 (class 1259 OID 21468)
-- Name: ix_participant_statuses_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_statuses_study_id ON public.participant_statuses USING btree (study_id);


--
-- TOC entry 5263 (class 1259 OID 21723)
-- Name: ix_participant_studies_participant_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_studies_participant_id ON public.participant_studies USING btree (participant_id);


--
-- TOC entry 5264 (class 1259 OID 21725)
-- Name: ix_participant_studies_site_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_studies_site_id ON public.participant_studies USING btree (site_id);


--
-- TOC entry 5265 (class 1259 OID 21726)
-- Name: ix_participant_studies_status_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_studies_status_id ON public.participant_studies USING btree (status_id);


--
-- TOC entry 5266 (class 1259 OID 21724)
-- Name: ix_participant_studies_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_studies_study_id ON public.participant_studies USING btree (study_id);


--
-- TOC entry 5267 (class 1259 OID 21727)
-- Name: ix_participant_studies_study_participant_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_studies_study_participant_id ON public.participant_studies USING btree (study_participant_id);


--
-- TOC entry 5282 (class 1259 OID 21813)
-- Name: ix_participant_variable_values_cust_var; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_variable_values_cust_var ON public.participant_variable_values USING btree (custom_variable_id);


--
-- TOC entry 5283 (class 1259 OID 21812)
-- Name: ix_participant_variable_values_part_study; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_variable_values_part_study ON public.participant_variable_values USING btree (participant_study_id);


--
-- TOC entry 5284 (class 1259 OID 21814)
-- Name: ix_participant_variable_values_response_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participant_variable_values_response_id ON public.participant_variable_values USING btree (response_id);


--
-- TOC entry 5257 (class 1259 OID 21670)
-- Name: ix_participants_email; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_participants_email ON public.participants USING btree (email);


--
-- TOC entry 5258 (class 1259 OID 21672)
-- Name: ix_participants_first_name; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participants_first_name ON public.participants USING btree (first_name);


--
-- TOC entry 5259 (class 1259 OID 21673)
-- Name: ix_participants_last_name; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participants_last_name ON public.participants USING btree (last_name);


--
-- TOC entry 5260 (class 1259 OID 21671)
-- Name: ix_participants_phone; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_participants_phone ON public.participants USING btree (phone);


--
-- TOC entry 5279 (class 1259 OID 21779)
-- Name: ix_question_options_question_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_question_options_question_id ON public.question_options USING btree (question_id);


--
-- TOC entry 5146 (class 1259 OID 22006)
-- Name: ix_questions_custom_variable_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_questions_custom_variable_id ON public.questions USING btree (custom_variable_id);


--
-- TOC entry 5254 (class 1259 OID 21652)
-- Name: ix_report_definitions_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_report_definitions_study_id ON public.report_definitions USING btree (study_id);


--
-- TOC entry 5167 (class 1259 OID 20842)
-- Name: ix_response_answers_question_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_response_answers_question_id ON public.response_answers USING btree (question_id);


--
-- TOC entry 5168 (class 1259 OID 20841)
-- Name: ix_response_answers_response_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_response_answers_response_id ON public.response_answers USING btree (response_id);


--
-- TOC entry 5157 (class 1259 OID 22049)
-- Name: ix_responses_participant_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_participant_id ON public.responses USING btree (participant_id);


--
-- TOC entry 5158 (class 1259 OID 22050)
-- Name: ix_responses_participant_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_participant_study_id ON public.responses USING btree (participant_study_id);


--
-- TOC entry 5159 (class 1259 OID 20816)
-- Name: ix_responses_session_token; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_session_token ON public.responses USING btree (session_token);


--
-- TOC entry 5160 (class 1259 OID 20815)
-- Name: ix_responses_status; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_status ON public.responses USING btree (status);


--
-- TOC entry 5161 (class 1259 OID 22048)
-- Name: ix_responses_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_study_id ON public.responses USING btree (study_id);


--
-- TOC entry 5162 (class 1259 OID 20814)
-- Name: ix_responses_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_survey_id ON public.responses USING btree (survey_id);


--
-- TOC entry 5163 (class 1259 OID 22047)
-- Name: ix_responses_survey_version_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_survey_version_id ON public.responses USING btree (survey_version_id);


--
-- TOC entry 5164 (class 1259 OID 20886)
-- Name: ix_responses_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_user_id ON public.responses USING btree (user_id);


--
-- TOC entry 5197 (class 1259 OID 21344)
-- Name: ix_sites_code; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_sites_code ON public.sites USING btree (code);


--
-- TOC entry 5198 (class 1259 OID 21345)
-- Name: ix_sites_organization_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_sites_organization_id ON public.sites USING btree (organization_id);


--
-- TOC entry 5201 (class 1259 OID 21369)
-- Name: ix_studies_irb_number; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_studies_irb_number ON public.studies USING btree (irb_number);


--
-- TOC entry 5202 (class 1259 OID 21367)
-- Name: ix_studies_short_name; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_studies_short_name ON public.studies USING btree (short_name);


--
-- TOC entry 5203 (class 1259 OID 21368)
-- Name: ix_studies_status; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_studies_status ON public.studies USING btree (status);


--
-- TOC entry 5238 (class 1259 OID 21541)
-- Name: ix_study_contact_relationships_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_contact_relationships_study_id ON public.study_contact_relationships USING btree (study_id);


--
-- TOC entry 5228 (class 1259 OID 21502)
-- Name: ix_study_custom_variables_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_custom_variables_study_id ON public.study_custom_variables USING btree (study_id);


--
-- TOC entry 5243 (class 1259 OID 21568)
-- Name: ix_study_events_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_events_study_id ON public.study_events USING btree (study_id);


--
-- TOC entry 5235 (class 1259 OID 21521)
-- Name: ix_study_recruitment_criteria_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_recruitment_criteria_study_id ON public.study_recruitment_criteria USING btree (study_id);


--
-- TOC entry 5206 (class 1259 OID 21395)
-- Name: ix_study_sites_site_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_sites_site_id ON public.study_sites USING btree (site_id);


--
-- TOC entry 5207 (class 1259 OID 21394)
-- Name: ix_study_sites_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_sites_study_id ON public.study_sites USING btree (study_id);


--
-- TOC entry 5212 (class 1259 OID 21423)
-- Name: ix_study_users_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_users_study_id ON public.study_users USING btree (study_id);


--
-- TOC entry 5213 (class 1259 OID 21424)
-- Name: ix_study_users_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_study_users_user_id ON public.study_users USING btree (user_id);


--
-- TOC entry 5188 (class 1259 OID 20911)
-- Name: ix_survey_assignments_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_assignments_survey_id ON public.survey_assignments USING btree (survey_id);


--
-- TOC entry 5189 (class 1259 OID 20910)
-- Name: ix_survey_assignments_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_assignments_user_id ON public.survey_assignments USING btree (user_id);


--
-- TOC entry 5154 (class 1259 OID 20796)
-- Name: ix_survey_sections_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_sections_survey_id ON public.survey_sections USING btree (survey_id);


--
-- TOC entry 5274 (class 1259 OID 21758)
-- Name: ix_survey_versions_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_versions_survey_id ON public.survey_versions USING btree (survey_id);


--
-- TOC entry 5140 (class 1259 OID 20772)
-- Name: ix_surveys_public_token; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_surveys_public_token ON public.surveys USING btree (public_token);


--
-- TOC entry 5141 (class 1259 OID 22000)
-- Name: ix_surveys_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_surveys_study_id ON public.surveys USING btree (study_id);


--
-- TOC entry 5298 (class 1259 OID 21907)
-- Name: ix_tasks_assigned_to_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_tasks_assigned_to_user_id ON public.tasks USING btree (assigned_to_user_id);


--
-- TOC entry 5299 (class 1259 OID 21906)
-- Name: ix_tasks_participant_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_tasks_participant_study_id ON public.tasks USING btree (participant_study_id);


--
-- TOC entry 5300 (class 1259 OID 21908)
-- Name: ix_tasks_status; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_tasks_status ON public.tasks USING btree (status);


--
-- TOC entry 5301 (class 1259 OID 21905)
-- Name: ix_tasks_study_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_tasks_study_id ON public.tasks USING btree (study_id);


--
-- TOC entry 5181 (class 1259 OID 20879)
-- Name: ix_users_email; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_users_email ON public.users USING btree (email);


--
-- TOC entry 5182 (class 1259 OID 21984)
-- Name: ix_users_organization_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_users_organization_id ON public.users USING btree (organization_id);


--
-- TOC entry 5183 (class 1259 OID 20880)
-- Name: ix_users_role; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_users_role ON public.users USING btree (role);


--
-- TOC entry 5329 (class 2606 OID 20854)
-- Name: audit_logs audit_logs_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT audit_logs_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5346 (class 2606 OID 21579)
-- Name: bulk_task_groups bulk_task_groups_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bulk_task_groups
    ADD CONSTRAINT bulk_task_groups_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5347 (class 2606 OID 21584)
-- Name: bulk_task_groups bulk_task_groups_trigger_event_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bulk_task_groups
    ADD CONSTRAINT bulk_task_groups_trigger_event_id_fkey FOREIGN KEY (trigger_event_id) REFERENCES public.study_events(id) ON DELETE SET NULL;


--
-- TOC entry 5372 (class 2606 OID 21930)
-- Name: communication_logs communication_logs_participant_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_logs
    ADD CONSTRAINT communication_logs_participant_id_fkey FOREIGN KEY (participant_id) REFERENCES public.participants(id) ON DELETE RESTRICT;


--
-- TOC entry 5373 (class 2606 OID 21925)
-- Name: communication_logs communication_logs_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_logs
    ADD CONSTRAINT communication_logs_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5374 (class 2606 OID 21935)
-- Name: communication_logs communication_logs_template_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_logs
    ADD CONSTRAINT communication_logs_template_id_fkey FOREIGN KEY (template_id) REFERENCES public.communication_templates(id) ON DELETE SET NULL;


--
-- TOC entry 5348 (class 2606 OID 21608)
-- Name: communication_templates communication_templates_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_templates
    ADD CONSTRAINT communication_templates_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5349 (class 2606 OID 21613)
-- Name: communication_templates communication_templates_trigger_event_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.communication_templates
    ADD CONSTRAINT communication_templates_trigger_event_id_fkey FOREIGN KEY (trigger_event_id) REFERENCES public.study_events(id) ON DELETE SET NULL;


--
-- TOC entry 5330 (class 2606 OID 22062)
-- Name: audit_logs fk_audit_logs_actor_user_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT fk_audit_logs_actor_user_id FOREIGN KEY (actor_user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5331 (class 2606 OID 22057)
-- Name: audit_logs fk_audit_logs_study_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT fk_audit_logs_study_id FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE SET NULL;


--
-- TOC entry 5316 (class 2606 OID 22009)
-- Name: logic_rules fk_logic_rules_if_question_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT fk_logic_rules_if_question_id FOREIGN KEY (if_question_id) REFERENCES public.questions(id) ON DELETE CASCADE;


--
-- TOC entry 5317 (class 2606 OID 22014)
-- Name: logic_rules fk_logic_rules_then_question_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT fk_logic_rules_then_question_id FOREIGN KEY (then_question_id) REFERENCES public.questions(id) ON DELETE CASCADE;


--
-- TOC entry 5318 (class 2606 OID 22019)
-- Name: logic_rules fk_logic_rules_then_status_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT fk_logic_rules_then_status_id FOREIGN KEY (then_status_id) REFERENCES public.participant_statuses(id) ON DELETE SET NULL;


--
-- TOC entry 5352 (class 2606 OID 21718)
-- Name: participant_studies fk_part_studies_site_study; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT fk_part_studies_site_study FOREIGN KEY (study_id, site_id) REFERENCES public.study_sites(study_id, site_id) ON DELETE RESTRICT;


--
-- TOC entry 5353 (class 2606 OID 21713)
-- Name: participant_studies fk_part_studies_status_study; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT fk_part_studies_status_study FOREIGN KEY (status_id, study_id) REFERENCES public.participant_statuses(id, study_id) ON DELETE RESTRICT;


--
-- TOC entry 5314 (class 2606 OID 22001)
-- Name: questions fk_questions_custom_variable_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions
    ADD CONSTRAINT fk_questions_custom_variable_id FOREIGN KEY (custom_variable_id) REFERENCES public.study_custom_variables(id) ON DELETE SET NULL;


--
-- TOC entry 5321 (class 2606 OID 22042)
-- Name: responses fk_responses_part_study_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT fk_responses_part_study_id FOREIGN KEY (participant_study_id) REFERENCES public.participant_studies(id) ON DELETE SET NULL;


--
-- TOC entry 5322 (class 2606 OID 22037)
-- Name: responses fk_responses_participant_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT fk_responses_participant_id FOREIGN KEY (participant_id) REFERENCES public.participants(id) ON DELETE SET NULL;


--
-- TOC entry 5323 (class 2606 OID 22032)
-- Name: responses fk_responses_study_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT fk_responses_study_id FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE SET NULL;


--
-- TOC entry 5324 (class 2606 OID 22027)
-- Name: responses fk_responses_survey_version_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT fk_responses_survey_version_id FOREIGN KEY (survey_version_id) REFERENCES public.survey_versions(id) ON DELETE SET NULL;


--
-- TOC entry 5325 (class 2606 OID 20881)
-- Name: responses fk_responses_user_id_users; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT fk_responses_user_id_users FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5313 (class 2606 OID 21995)
-- Name: surveys fk_surveys_study_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys
    ADD CONSTRAINT fk_surveys_study_id FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE SET NULL;


--
-- TOC entry 5368 (class 2606 OID 21900)
-- Name: tasks fk_tasks_participant_study_scope; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tasks
    ADD CONSTRAINT fk_tasks_participant_study_scope FOREIGN KEY (participant_study_id, study_id) REFERENCES public.participant_studies(id, study_id) ON DELETE CASCADE;


--
-- TOC entry 5332 (class 2606 OID 21979)
-- Name: users fk_users_organization_id; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT fk_users_organization_id FOREIGN KEY (organization_id) REFERENCES public.organizations(id) ON DELETE SET NULL;


--
-- TOC entry 5319 (class 2606 OID 20758)
-- Name: logic_rules logic_rules_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT logic_rules_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5375 (class 2606 OID 21967)
-- Name: participant_consents participant_consents_counter_signed_by_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_consents
    ADD CONSTRAINT participant_consents_counter_signed_by_user_id_fkey FOREIGN KEY (counter_signed_by_user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5376 (class 2606 OID 21957)
-- Name: participant_consents participant_consents_participant_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_consents
    ADD CONSTRAINT participant_consents_participant_study_id_fkey FOREIGN KEY (participant_study_id) REFERENCES public.participant_studies(id) ON DELETE RESTRICT;


--
-- TOC entry 5377 (class 2606 OID 21972)
-- Name: participant_consents participant_consents_pdf_document_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_consents
    ADD CONSTRAINT participant_consents_pdf_document_id_fkey FOREIGN KEY (pdf_document_id) REFERENCES public.documents(id) ON DELETE SET NULL;


--
-- TOC entry 5378 (class 2606 OID 21962)
-- Name: participant_consents participant_consents_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_consents
    ADD CONSTRAINT participant_consents_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE RESTRICT;


--
-- TOC entry 5364 (class 2606 OID 21839)
-- Name: participant_contacts participant_contacts_contacted_by_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_contacts
    ADD CONSTRAINT participant_contacts_contacted_by_user_id_fkey FOREIGN KEY (contacted_by_user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5365 (class 2606 OID 21834)
-- Name: participant_contacts participant_contacts_participant_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_contacts
    ADD CONSTRAINT participant_contacts_participant_study_id_fkey FOREIGN KEY (participant_study_id) REFERENCES public.participant_studies(id) ON DELETE CASCADE;


--
-- TOC entry 5366 (class 2606 OID 21859)
-- Name: participant_events participant_events_participant_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_events
    ADD CONSTRAINT participant_events_participant_study_id_fkey FOREIGN KEY (participant_study_id) REFERENCES public.participant_studies(id) ON DELETE CASCADE;


--
-- TOC entry 5367 (class 2606 OID 21864)
-- Name: participant_events participant_events_study_event_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_events
    ADD CONSTRAINT participant_events_study_event_id_fkey FOREIGN KEY (study_event_id) REFERENCES public.study_events(id) ON DELETE CASCADE;


--
-- TOC entry 5340 (class 2606 OID 21463)
-- Name: participant_statuses participant_statuses_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_statuses
    ADD CONSTRAINT participant_statuses_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5354 (class 2606 OID 21693)
-- Name: participant_studies participant_studies_participant_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT participant_studies_participant_id_fkey FOREIGN KEY (participant_id) REFERENCES public.participants(id) ON DELETE RESTRICT;


--
-- TOC entry 5355 (class 2606 OID 21703)
-- Name: participant_studies participant_studies_site_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT participant_studies_site_id_fkey FOREIGN KEY (site_id) REFERENCES public.sites(id) ON DELETE SET NULL;


--
-- TOC entry 5356 (class 2606 OID 21708)
-- Name: participant_studies participant_studies_status_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT participant_studies_status_id_fkey FOREIGN KEY (status_id) REFERENCES public.participant_statuses(id) ON DELETE RESTRICT;


--
-- TOC entry 5357 (class 2606 OID 21698)
-- Name: participant_studies participant_studies_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_studies
    ADD CONSTRAINT participant_studies_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE RESTRICT;


--
-- TOC entry 5361 (class 2606 OID 21802)
-- Name: participant_variable_values participant_variable_values_custom_variable_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_variable_values
    ADD CONSTRAINT participant_variable_values_custom_variable_id_fkey FOREIGN KEY (custom_variable_id) REFERENCES public.study_custom_variables(id) ON DELETE CASCADE;


--
-- TOC entry 5362 (class 2606 OID 21797)
-- Name: participant_variable_values participant_variable_values_participant_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_variable_values
    ADD CONSTRAINT participant_variable_values_participant_study_id_fkey FOREIGN KEY (participant_study_id) REFERENCES public.participant_studies(id) ON DELETE CASCADE;


--
-- TOC entry 5363 (class 2606 OID 21807)
-- Name: participant_variable_values participant_variable_values_response_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.participant_variable_values
    ADD CONSTRAINT participant_variable_values_response_id_fkey FOREIGN KEY (response_id) REFERENCES public.responses(id) ON DELETE SET NULL;


--
-- TOC entry 5360 (class 2606 OID 21774)
-- Name: question_options question_options_question_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.question_options
    ADD CONSTRAINT question_options_question_id_fkey FOREIGN KEY (question_id) REFERENCES public.questions(id) ON DELETE CASCADE;


--
-- TOC entry 5315 (class 2606 OID 20740)
-- Name: questions questions_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions
    ADD CONSTRAINT questions_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5350 (class 2606 OID 21647)
-- Name: report_definitions report_definitions_created_by_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.report_definitions
    ADD CONSTRAINT report_definitions_created_by_user_id_fkey FOREIGN KEY (created_by_user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5351 (class 2606 OID 21642)
-- Name: report_definitions report_definitions_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.report_definitions
    ADD CONSTRAINT report_definitions_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5327 (class 2606 OID 20836)
-- Name: response_answers response_answers_question_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers
    ADD CONSTRAINT response_answers_question_id_fkey FOREIGN KEY (question_id) REFERENCES public.questions(id) ON DELETE CASCADE;


--
-- TOC entry 5328 (class 2606 OID 20831)
-- Name: response_answers response_answers_response_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers
    ADD CONSTRAINT response_answers_response_id_fkey FOREIGN KEY (response_id) REFERENCES public.responses(id) ON DELETE CASCADE;


--
-- TOC entry 5326 (class 2606 OID 20809)
-- Name: responses responses_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT responses_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5335 (class 2606 OID 21339)
-- Name: sites sites_organization_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.sites
    ADD CONSTRAINT sites_organization_id_fkey FOREIGN KEY (organization_id) REFERENCES public.organizations(id) ON DELETE RESTRICT;


--
-- TOC entry 5343 (class 2606 OID 21536)
-- Name: study_contact_relationships study_contact_relationships_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_contact_relationships
    ADD CONSTRAINT study_contact_relationships_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5341 (class 2606 OID 21497)
-- Name: study_custom_variables study_custom_variables_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_custom_variables
    ADD CONSTRAINT study_custom_variables_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5344 (class 2606 OID 21563)
-- Name: study_events study_events_relative_to_event_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_events
    ADD CONSTRAINT study_events_relative_to_event_id_fkey FOREIGN KEY (relative_to_event_id) REFERENCES public.study_events(id) ON DELETE SET NULL;


--
-- TOC entry 5345 (class 2606 OID 21558)
-- Name: study_events study_events_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_events
    ADD CONSTRAINT study_events_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5342 (class 2606 OID 21516)
-- Name: study_recruitment_criteria study_recruitment_criteria_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_recruitment_criteria
    ADD CONSTRAINT study_recruitment_criteria_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5336 (class 2606 OID 21389)
-- Name: study_sites study_sites_site_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_sites
    ADD CONSTRAINT study_sites_site_id_fkey FOREIGN KEY (site_id) REFERENCES public.sites(id) ON DELETE CASCADE;


--
-- TOC entry 5337 (class 2606 OID 21384)
-- Name: study_sites study_sites_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_sites
    ADD CONSTRAINT study_sites_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5338 (class 2606 OID 21413)
-- Name: study_users study_users_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_users
    ADD CONSTRAINT study_users_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


--
-- TOC entry 5339 (class 2606 OID 21418)
-- Name: study_users study_users_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.study_users
    ADD CONSTRAINT study_users_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;


--
-- TOC entry 5333 (class 2606 OID 20905)
-- Name: survey_assignments survey_assignments_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT survey_assignments_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5334 (class 2606 OID 20900)
-- Name: survey_assignments survey_assignments_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT survey_assignments_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;


--
-- TOC entry 5320 (class 2606 OID 20791)
-- Name: survey_sections survey_sections_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_sections
    ADD CONSTRAINT survey_sections_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5358 (class 2606 OID 21753)
-- Name: survey_versions survey_versions_published_by_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_versions
    ADD CONSTRAINT survey_versions_published_by_user_id_fkey FOREIGN KEY (published_by_user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5359 (class 2606 OID 21748)
-- Name: survey_versions survey_versions_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_versions
    ADD CONSTRAINT survey_versions_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 5369 (class 2606 OID 21895)
-- Name: tasks tasks_assigned_to_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tasks
    ADD CONSTRAINT tasks_assigned_to_user_id_fkey FOREIGN KEY (assigned_to_user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 5370 (class 2606 OID 21890)
-- Name: tasks tasks_participant_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tasks
    ADD CONSTRAINT tasks_participant_study_id_fkey FOREIGN KEY (participant_study_id) REFERENCES public.participant_studies(id) ON DELETE CASCADE;


--
-- TOC entry 5371 (class 2606 OID 21885)
-- Name: tasks tasks_study_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.tasks
    ADD CONSTRAINT tasks_study_id_fkey FOREIGN KEY (study_id) REFERENCES public.studies(id) ON DELETE CASCADE;


-- Completed on 2026-08-21 23:12:17

--
-- PostgreSQL database dump complete
--

\unrestrict aRIW93zeasSefbDzQ0vGnAr9WNUdYRWbQumvrNg2ZEztGfv3oFNS8AlNrb1dYLl

