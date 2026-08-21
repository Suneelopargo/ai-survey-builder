import React, { useEffect, useState } from "react";
import { Sparkles, Check } from "lucide-react";
import { surveysApi } from "../../api/surveysApi.js";
import { responsesApi } from "../../api/responsesApi.js";
import { generateSessionToken, getStoredAuthUser } from "../../utils/session.js";
import { Login } from "../auth/Login.jsx";
import { PublicQuestionControl } from "./PublicQuestionControl.jsx";

export function isPublicQuestionVisible(question, survey, answers) {
  if (!survey?.logic_rules) return true;
  return !survey.logic_rules.some(
    (rule) =>
      rule.then_question_id === question.id &&
      (rule.condition === "is"
        ? String(answers[rule.if_question_id] ?? "") !== rule.value
        : String(answers[rule.if_question_id] ?? "") === rule.value)
  );
}

export function PublicSurvey({ token }) {
  const [auth, setAuth] = useState(getStoredAuthUser);
  const [survey, setSurvey] = useState(null);
  const [answers, setAnswers] = useState({});
  const [sent, setSent] = useState(false);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(Boolean(auth));
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    if (auth) {
      surveysApi
        .getPublicSurvey(token)
        .then((value) =>
          setSurvey({
            ...value,
            questions: value.questions.map((question) => ({
              ...question,
              options: [
                "Single Choice",
                "Multiple Choice",
                "Dropdown",
                "Yes / No",
              ].includes(question.type)
                ? question.options
                : [],
            })),
          })
        )
        .catch((err) => {
          try {
            setError(
              JSON.parse(err.message).detail || "This survey is unavailable or closed."
            );
          } catch {
            setError("This survey is unavailable or closed.");
          }
        })
        .finally(() => setLoading(false));
    }
  }, [token, auth]);

  if (!auth) return <Login onLogin={setAuth} />;

  async function submit() {
    const hidden = new Set();
    survey.logic_rules.forEach((rule) => {
      const actual = String(answers[rule.if_question_id] ?? "");
      const visible =
        rule.condition === "is" ? actual === rule.value : actual !== rule.value;
      if (!visible) hidden.add(rule.then_question_id);
    });

    const missing = survey.questions.filter(
      (q) =>
        q.required &&
        !hidden.has(q.id) &&
        (answers[q.id] === undefined ||
          answers[q.id] === null ||
          String(answers[q.id]).trim() === "")
    );
    if (missing.length) {
      setError(`Please answer: ${missing.map((q) => q.text).join("; ")}`);
      return;
    }

    setSubmitting(true);
    setError("");
    try {
      const sessionToken =
        sessionStorage.getItem("survey-session") || generateSessionToken();
      sessionStorage.setItem("survey-session", sessionToken);
      const answerPayload = Object.entries(answers).map(([question_id, value]) => ({
        question_id: Number(question_id),
        value,
      }));
      await responsesApi.submitPublicResponse(token, answerPayload, sessionToken);
      setSent(true);
    } catch (e) {
      try {
        setError(JSON.parse(e.message).detail || "Unable to submit this survey.");
      } catch {
        setError("Unable to submit this survey.");
      }
    } finally {
      setSubmitting(false);
    }
  }

  if (loading) {
    return (
      <div className="public-shell">
        <p>Loading survey…</p>
      </div>
    );
  }

  if (sent && survey) {
    return (
      <div className="public-shell">
        <div className="public-card">
          <div className="public-complete-head">
            <div className="respondent-brand">
              <span>
                <Sparkles size={16} />
              </span>
              <b>Survey respondent</b>
            </div>
            <button
              className="btn secondary"
              onClick={() => {
                sessionStorage.clear();
                setAuth(null);
              }}
            >
              Log out
            </button>
          </div>
          <div className="success-mark">
            <Check size={24} />
          </div>
          <h1>{survey.thank_you_message}</h1>
          <p>Your response has been recorded successfully.</p>
          <button
            className="btn secondary"
            onClick={() => {
              sessionStorage.removeItem("survey-session");
              setSent(false);
              setAnswers({});
            }}
          >
            Submit another response
          </button>
        </div>
      </div>
    );
  }

  if (error && !survey) {
    return (
      <div className="public-shell">
        <div className="public-card">
          <h1>Survey unavailable</h1>
          <p>{error}</p>
        </div>
      </div>
    );
  }

  if (!survey) {
    return (
      <div className="public-shell">
        <div className="public-card">
          <h1>Survey unavailable</h1>
          <p>
            We could not load this survey. Please use the secure link shared by the
            administrator.
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="public-shell">
      <div className={`public-card ${submitting ? "is-submitting" : ""}`}>
        <h1>{survey.title}</h1>
        <p>{survey.description}</p>
        {survey.questions
          .filter((question) => isPublicQuestionVisible(question, survey, answers))
          .map((question) =>
            question.type === "Section / Page" ? (
              <PublicQuestionControl question={question} key={question.id} />
            ) : (
              <label className="public-question" key={question.id}>
                <b>
                  {question.text}
                  {question.required && <em> *</em>}
                </b>
                <PublicQuestionControl
                  question={question}
                  value={answers[question.id]}
                  disabled={submitting}
                  onChange={(value) =>
                    setAnswers((previous) => ({ ...previous, [question.id]: value }))
                  }
                />
              </label>
            )
          )}
        {error && <p className="error-text">{error}</p>}
        <button className="btn primary" disabled={submitting} onClick={submit}>
          {submitting ? (
            <>
              <span className="button-spinner" /> Submitting…
            </>
          ) : (
            "Submit Survey"
          )}
        </button>
        {submitting && (
          <div className="submit-progress" role="status" aria-live="polite">
            <span className="progress-spinner" />
            <div>
              <b>Submitting your response</b>
              <small>Please wait while we save your answers.</small>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default PublicSurvey;
