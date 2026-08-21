--
-- PostgreSQL database dump
--

\restrict MIUE6UhQXvaji5J15tcUBQGPzHE0JuHSO6PokbqSBqqkJh0JNAKjbQgwkVqfj5i

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-08-21 21:14:01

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
    survey_id integer NOT NULL,
    action character varying(50) NOT NULL,
    created_at timestamp with time zone DEFAULT now()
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
-- TOC entry 5141 (class 0 OID 0)
-- Dependencies: 232
-- Name: audit_logs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.audit_logs_id_seq OWNED BY public.audit_logs.id;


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
    then_question_id integer NOT NULL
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
-- TOC entry 5142 (class 0 OID 0)
-- Dependencies: 223
-- Name: logic_rules_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.logic_rules_id_seq OWNED BY public.logic_rules.id;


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
    options_json text NOT NULL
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
-- TOC entry 5143 (class 0 OID 0)
-- Dependencies: 221
-- Name: questions_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.questions_id_seq OWNED BY public.questions.id;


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
-- TOC entry 5144 (class 0 OID 0)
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
    user_id integer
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
-- TOC entry 5145 (class 0 OID 0)
-- Dependencies: 228
-- Name: responses_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.responses_id_seq OWNED BY public.responses.id;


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
-- TOC entry 5146 (class 0 OID 0)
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
-- TOC entry 5147 (class 0 OID 0)
-- Dependencies: 226
-- Name: survey_sections_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.survey_sections_id_seq OWNED BY public.survey_sections.id;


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
    updated_at timestamp with time zone DEFAULT now()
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
-- TOC entry 5148 (class 0 OID 0)
-- Dependencies: 219
-- Name: surveys_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.surveys_id_seq OWNED BY public.surveys.id;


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
    created_at timestamp with time zone DEFAULT now()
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
-- TOC entry 5149 (class 0 OID 0)
-- Dependencies: 234
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- TOC entry 4913 (class 2604 OID 20847)
-- Name: audit_logs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs ALTER COLUMN id SET DEFAULT nextval('public.audit_logs_id_seq'::regclass);


--
-- TOC entry 4904 (class 2604 OID 20749)
-- Name: logic_rules id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules ALTER COLUMN id SET DEFAULT nextval('public.logic_rules_id_seq'::regclass);


--
-- TOC entry 4903 (class 2604 OID 20728)
-- Name: questions id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions ALTER COLUMN id SET DEFAULT nextval('public.questions_id_seq'::regclass);


--
-- TOC entry 4911 (class 2604 OID 20821)
-- Name: response_answers id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers ALTER COLUMN id SET DEFAULT nextval('public.response_answers_id_seq'::regclass);


--
-- TOC entry 4908 (class 2604 OID 20801)
-- Name: responses id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses ALTER COLUMN id SET DEFAULT nextval('public.responses_id_seq'::regclass);


--
-- TOC entry 4919 (class 2604 OID 20891)
-- Name: survey_assignments id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments ALTER COLUMN id SET DEFAULT nextval('public.survey_assignments_id_seq'::regclass);


--
-- TOC entry 4905 (class 2604 OID 20779)
-- Name: survey_sections id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_sections ALTER COLUMN id SET DEFAULT nextval('public.survey_sections_id_seq'::regclass);


--
-- TOC entry 4900 (class 2604 OID 20711)
-- Name: surveys id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys ALTER COLUMN id SET DEFAULT nextval('public.surveys_id_seq'::regclass);


--
-- TOC entry 4915 (class 2604 OID 20864)
-- Name: users id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- TOC entry 5123 (class 0 OID 20763)
-- Dependencies: 225
-- Data for Name: alembic_version; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.alembic_version (version_num) FROM stdin;
0005_survey_assignments
\.


--
-- TOC entry 5131 (class 0 OID 20844)
-- Dependencies: 233
-- Data for Name: audit_logs; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.audit_logs (id, survey_id, action, created_at) FROM stdin;
15	3	created	2026-08-18 23:54:01.810857+05:30
16	3	published	2026-08-18 23:54:01.993116+05:30
17	3	updated	2026-08-18 23:57:56.524769+05:30
18	3	published	2026-08-18 23:57:56.770418+05:30
19	4	created	2026-08-19 00:14:42.27973+05:30
20	5	created	2026-08-19 00:14:46.135134+05:30
21	5	updated	2026-08-19 11:30:53.606115+05:30
22	5	published	2026-08-19 11:30:53.874108+05:30
\.


--
-- TOC entry 5122 (class 0 OID 20746)
-- Dependencies: 224
-- Data for Name: logic_rules; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.logic_rules (id, survey_id, if_question_id, condition, value, then_question_id) FROM stdin;
7	3	89	is	Less than 1 year	91
8	3	89	is	1-5 years	92
9	3	89	is	6-10 years	92
10	3	89	is	More than 10 years	95
11	3	90	is	Vaping products	93
12	5	105	is	Poor	106
13	5	105	is	Average	106
\.


--
-- TOC entry 5120 (class 0 OID 20725)
-- Dependencies: 222
-- Data for Name: questions; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.questions (id, survey_id, "position", type, text, required, options_json) FROM stdin;
87	3	0	Short Text	Whats your Name?	t	[""]
88	3	1	Date	What is your age?	t	[]
89	3	2	Single Choice	How long have you been smoking?	t	["Less than 1 year", "1-5 years", "6-10 years", "More than 10 years"]
90	3	3	Multiple Choice	What type of tobacco products do you currently use?	t	["Cigarettes", "Cigars", "Pipe tobacco", "Vaping products", "Other"]
91	3	4	Rating	On a scale of 1 to 10, how important is it for you to quit smoking?	t	[]
92	3	5	Yes / No	Have you tried to quit smoking in the past?	t	[]
93	3	6	Dropdown	If yes, what methods have you tried to quit smoking?	t	["Nicotine patches", "Prescription medications", "Support groups", "Cold turkey", "Other"]
94	3	7	Short Text	How many cigarettes do you smoke per day?	t	[]
95	3	8	Paragraph	Please describe any challenges you've faced while trying to quit smoking.	f	[]
96	3	9	Date	When did you start using tobacco products?	t	[]
97	3	10	Net Promoter Score	On a scale of 0 to 10, how likely are you to recommend smoking cessation programs to a friend?	t	[]
98	4	0	Rating	How satisfied are you with your overall experience?	t	[]
99	4	1	Dropdown	Which part of the experience stood out most?	f	["Service quality", "Communication", "Speed", "Value"]
100	4	2	Paragraph	What could we improve?	f	[]
104	5	0	Rating	How would you rate the quality of care you received?	t	[]
105	5	1	Dropdown	How would you rate the wait time?	t	["Excellent", "Good", "Average", "Poor"]
106	5	2	Paragraph	What would improve your next visit?	f	[]
\.


--
-- TOC entry 5129 (class 0 OID 20818)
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
-- TOC entry 5127 (class 0 OID 20798)
-- Dependencies: 229
-- Data for Name: responses; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.responses (id, survey_id, status, session_token, started_at, completed_at, user_id) FROM stdin;
1	3	COMPLETED	2	2026-08-19 00:13:05.298105+05:30	2026-08-19 00:13:05.357262+05:30	2
2	5	COMPLETED	2	2026-08-19 11:31:57.130207+05:30	2026-08-19 11:31:57.140245+05:30	2
3	5	COMPLETED	5	2026-08-19 12:29:43.222276+05:30	2026-08-19 12:29:43.229569+05:30	5
\.


--
-- TOC entry 5135 (class 0 OID 20888)
-- Dependencies: 237
-- Data for Name: survey_assignments; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.survey_assignments (id, user_id, survey_id, assigned_at) FROM stdin;
1	5	5	2026-08-19 12:28:34.451752+05:30
2	5	3	2026-08-19 12:28:37.389626+05:30
\.


--
-- TOC entry 5125 (class 0 OID 20776)
-- Dependencies: 227
-- Data for Name: survey_sections; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.survey_sections (id, survey_id, title, description, "position") FROM stdin;
\.


--
-- TOC entry 5118 (class 0 OID 20708)
-- Dependencies: 220
-- Data for Name: surveys; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.surveys (id, title, description, status, anonymous_responses, allow_multiple_responses, show_progress_bar, thank_you_message, public_token, created_at, updated_at) FROM stdin;
3	Clinical Research Survey for Smoker Patients	This survey aims to gather information about the experiences, behaviors, and attitudes of patients who smoke. Your responses will help us improve clinical research and tailor interventions for smoking cessation.	PUBLISHED	t	f	t	Thank you for your valuable feedback!	u62xExW8tMpcbjjNOoVR_cQeLpTi04Rb-JzmGhjJYG4	2026-08-18 23:54:01.810857+05:30	2026-08-18 23:54:01.993116+05:30
4	Customer Satisfaction	Measure satisfaction, service quality, and improvement opportunities.	DRAFT	t	f	t	Thank you for your valuable feedback!	frCUG2C2DDBq2hhvPhCN5NSjjO3fevCHZDtYtsMN05U	2026-08-19 00:14:42.27973+05:30	2026-08-19 00:14:42.27973+05:30
5	Patient Satisfaction	Capture feedback on care, communication, wait time, and follow-up.	PUBLISHED	t	f	t	Thank you for your valuable feedback!	97_Jb5k8QsHqbhSIMo-ZMGWNonNeUs2P4CWOYNTynIc	2026-08-19 00:14:46.135134+05:30	2026-08-19 11:30:53.606115+05:30
\.


--
-- TOC entry 5133 (class 0 OID 20861)
-- Dependencies: 235
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (id, email, password_hash, role, is_active, created_at) FROM stdin;
1	admin@example.com	$argon2id$v=19$m=65536,t=3,p=4$r9SxEmWrPZBnBUo6L2d5ng$9fKkY1FezMvOKx6R+ptFn2HNOVflf/EGWLz07s3wlXY	ADMIN	t	2026-08-18 22:24:51.553238+05:30
2	respondent@example.com	$argon2id$v=19$m=65536,t=3,p=4$r9SxEmWrPZBnBUo6L2d5ng$9fKkY1FezMvOKx6R+ptFn2HNOVflf/EGWLz07s3wlXY	USER	t	2026-08-18 22:25:13.785307+05:30
3	test_user_unique_1234567@example.com	$argon2id$v=19$m=65536,t=3,p=4$AZKKuESzj8+CPeHnF7x1Lg$lZzJ+i3DaztAR6pV1stwS46Fxu9lhE7oDtWEukuHbDc	USER	t	2026-08-19 11:48:52.340173+05:30
4	test_user_unique_7654321@example.com	$argon2id$v=19$m=65536,t=3,p=4$W69v54BIivhaXIIf/cT19Q$izoTjyx8faj3DdCJnK0nPH4NnUr2fL6r7kaPKkmDeoM	USER	t	2026-08-19 11:48:57.006841+05:30
5	suneelkumar@test.com	$argon2id$v=19$m=65536,t=3,p=4$Hk5oZcviEUvBilt7REDSjQ$5Q8o35381vrzHa00rNmAa4elWPnWmuzl0tUA6RDjY/w	USER	t	2026-08-19 12:28:02.91752+05:30
\.


--
-- TOC entry 5150 (class 0 OID 0)
-- Dependencies: 232
-- Name: audit_logs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.audit_logs_id_seq', 22, true);


--
-- TOC entry 5151 (class 0 OID 0)
-- Dependencies: 223
-- Name: logic_rules_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.logic_rules_id_seq', 13, true);


--
-- TOC entry 5152 (class 0 OID 0)
-- Dependencies: 221
-- Name: questions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.questions_id_seq', 106, true);


--
-- TOC entry 5153 (class 0 OID 0)
-- Dependencies: 230
-- Name: response_answers_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.response_answers_id_seq', 11, true);


--
-- TOC entry 5154 (class 0 OID 0)
-- Dependencies: 228
-- Name: responses_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.responses_id_seq', 3, true);


--
-- TOC entry 5155 (class 0 OID 0)
-- Dependencies: 236
-- Name: survey_assignments_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.survey_assignments_id_seq', 2, true);


--
-- TOC entry 5156 (class 0 OID 0)
-- Dependencies: 226
-- Name: survey_sections_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.survey_sections_id_seq', 1, false);


--
-- TOC entry 5157 (class 0 OID 0)
-- Dependencies: 219
-- Name: surveys_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.surveys_id_seq', 5, true);


--
-- TOC entry 5158 (class 0 OID 0)
-- Dependencies: 234
-- Name: users_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_id_seq', 5, true);


--
-- TOC entry 4931 (class 2606 OID 20768)
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- TOC entry 4946 (class 2606 OID 20853)
-- Name: audit_logs audit_logs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT audit_logs_pkey PRIMARY KEY (id);


--
-- TOC entry 4929 (class 2606 OID 20757)
-- Name: logic_rules logic_rules_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT logic_rules_pkey PRIMARY KEY (id);


--
-- TOC entry 4927 (class 2606 OID 20739)
-- Name: questions questions_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions
    ADD CONSTRAINT questions_pkey PRIMARY KEY (id);


--
-- TOC entry 4944 (class 2606 OID 20830)
-- Name: response_answers response_answers_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers
    ADD CONSTRAINT response_answers_pkey PRIMARY KEY (id);


--
-- TOC entry 4940 (class 2606 OID 20808)
-- Name: responses responses_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT responses_pkey PRIMARY KEY (id);


--
-- TOC entry 4957 (class 2606 OID 20897)
-- Name: survey_assignments survey_assignments_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT survey_assignments_pkey PRIMARY KEY (id);


--
-- TOC entry 4934 (class 2606 OID 20790)
-- Name: survey_sections survey_sections_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_sections
    ADD CONSTRAINT survey_sections_pkey PRIMARY KEY (id);


--
-- TOC entry 4923 (class 2606 OID 20723)
-- Name: surveys surveys_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys
    ADD CONSTRAINT surveys_pkey PRIMARY KEY (id);


--
-- TOC entry 4959 (class 2606 OID 20899)
-- Name: survey_assignments uq_survey_assignments_user_survey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT uq_survey_assignments_user_survey UNIQUE (user_id, survey_id);


--
-- TOC entry 4925 (class 2606 OID 20771)
-- Name: surveys uq_surveys_public_token; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.surveys
    ADD CONSTRAINT uq_surveys_public_token UNIQUE (public_token);


--
-- TOC entry 4951 (class 2606 OID 20878)
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- TOC entry 4953 (class 2606 OID 20876)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- TOC entry 4947 (class 1259 OID 20859)
-- Name: ix_audit_logs_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_audit_logs_survey_id ON public.audit_logs USING btree (survey_id);


--
-- TOC entry 4941 (class 1259 OID 20842)
-- Name: ix_response_answers_question_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_response_answers_question_id ON public.response_answers USING btree (question_id);


--
-- TOC entry 4942 (class 1259 OID 20841)
-- Name: ix_response_answers_response_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_response_answers_response_id ON public.response_answers USING btree (response_id);


--
-- TOC entry 4935 (class 1259 OID 20816)
-- Name: ix_responses_session_token; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_session_token ON public.responses USING btree (session_token);


--
-- TOC entry 4936 (class 1259 OID 20815)
-- Name: ix_responses_status; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_status ON public.responses USING btree (status);


--
-- TOC entry 4937 (class 1259 OID 20814)
-- Name: ix_responses_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_survey_id ON public.responses USING btree (survey_id);


--
-- TOC entry 4938 (class 1259 OID 20886)
-- Name: ix_responses_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_responses_user_id ON public.responses USING btree (user_id);


--
-- TOC entry 4954 (class 1259 OID 20911)
-- Name: ix_survey_assignments_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_assignments_survey_id ON public.survey_assignments USING btree (survey_id);


--
-- TOC entry 4955 (class 1259 OID 20910)
-- Name: ix_survey_assignments_user_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_assignments_user_id ON public.survey_assignments USING btree (user_id);


--
-- TOC entry 4932 (class 1259 OID 20796)
-- Name: ix_survey_sections_survey_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_survey_sections_survey_id ON public.survey_sections USING btree (survey_id);


--
-- TOC entry 4921 (class 1259 OID 20772)
-- Name: ix_surveys_public_token; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_surveys_public_token ON public.surveys USING btree (public_token);


--
-- TOC entry 4948 (class 1259 OID 20879)
-- Name: ix_users_email; Type: INDEX; Schema: public; Owner: postgres
--

CREATE UNIQUE INDEX ix_users_email ON public.users USING btree (email);


--
-- TOC entry 4949 (class 1259 OID 20880)
-- Name: ix_users_role; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_users_role ON public.users USING btree (role);


--
-- TOC entry 4967 (class 2606 OID 20854)
-- Name: audit_logs audit_logs_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.audit_logs
    ADD CONSTRAINT audit_logs_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 4963 (class 2606 OID 20881)
-- Name: responses fk_responses_user_id_users; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT fk_responses_user_id_users FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE SET NULL;


--
-- TOC entry 4961 (class 2606 OID 20758)
-- Name: logic_rules logic_rules_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.logic_rules
    ADD CONSTRAINT logic_rules_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 4960 (class 2606 OID 20740)
-- Name: questions questions_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.questions
    ADD CONSTRAINT questions_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 4965 (class 2606 OID 20836)
-- Name: response_answers response_answers_question_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers
    ADD CONSTRAINT response_answers_question_id_fkey FOREIGN KEY (question_id) REFERENCES public.questions(id) ON DELETE CASCADE;


--
-- TOC entry 4966 (class 2606 OID 20831)
-- Name: response_answers response_answers_response_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.response_answers
    ADD CONSTRAINT response_answers_response_id_fkey FOREIGN KEY (response_id) REFERENCES public.responses(id) ON DELETE CASCADE;


--
-- TOC entry 4964 (class 2606 OID 20809)
-- Name: responses responses_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.responses
    ADD CONSTRAINT responses_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 4968 (class 2606 OID 20905)
-- Name: survey_assignments survey_assignments_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT survey_assignments_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


--
-- TOC entry 4969 (class 2606 OID 20900)
-- Name: survey_assignments survey_assignments_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_assignments
    ADD CONSTRAINT survey_assignments_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.users(id) ON DELETE CASCADE;


--
-- TOC entry 4962 (class 2606 OID 20791)
-- Name: survey_sections survey_sections_survey_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.survey_sections
    ADD CONSTRAINT survey_sections_survey_id_fkey FOREIGN KEY (survey_id) REFERENCES public.surveys(id) ON DELETE CASCADE;


-- Completed on 2026-08-21 21:14:01

--
-- PostgreSQL database dump complete
--

\unrestrict MIUE6UhQXvaji5J15tcUBQGPzHE0JuHSO6PokbqSBqqkJh0JNAKjbQgwkVqfj5i

