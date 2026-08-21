import React, { useEffect, useState } from "react";
import { Sparkles, ClipboardList, ArrowRight, Eye, X } from "lucide-react";
import { assignmentsApi } from "../../api/assignmentsApi.js";
import { responsesApi } from "../../api/responsesApi.js";
import { formatDateTime } from "../../utils/formatters.js";

export function UserHome({ onLogout }) {
  const [assigned, setAssigned] = useState([]);
  const [responses, setResponses] = useState([]);
  const [selectedResponse, setSelectedResponse] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    assignmentsApi
      .getMyAssignedSurveys()
      .then(setAssigned)
      .catch(() => setError("Unable to load your assigned surveys."));

    responsesApi
      .listMyResponses()
      .then(setResponses)
      .catch(() => setError("Unable to load your response history."));
  }, []);

  return (
    <div className="public-shell">
      <div className="public-card respondent-home">
        <div className="actions">
          <div className="respondent-brand">
            <span>
              <Sparkles size={16} />
            </span>
            <b>Survey respondent</b>
          </div>
          <button className="btn secondary" onClick={onLogout}>
            Log out
          </button>
        </div>
        <div className="respondent-intro">
          <span className="eyebrow">Your response space</span>
          <h1>Complete a survey</h1>
          <p>
            Surveys assigned to you by an administrator appear below. Select one to give your response.
          </p>
        </div>

        <div className="history-section">
          <div className="section-heading">
            <div>
              <h2>Surveys assigned to you</h2>
              <p>Only surveys an administrator has assigned to your account appear here.</p>
            </div>
            <span className="history-count">{assigned.length}</span>
          </div>
          {error && <p className="error-text">{error}</p>}
          {assigned.length ? (
            assigned.map((survey) => (
              <div className="response-card" key={survey.id}>
                <div>
                  <b>{survey.title}</b>
                  <small>{survey.description || "No description provided"}</small>
                </div>
                <div className="response-actions">
                  {survey.completed && <span className="status-pill completed">Submitted</span>}
                  <a className="btn primary small" href={`/survey/${survey.public_token}`}>
                    {survey.completed ? "View / Submit again" : "Open Survey"} <ArrowRight size={14} />
                  </a>
                </div>
              </div>
            ))
          ) : (
            <div className="history-empty">
              <ClipboardList size={20} />
              <b>No surveys assigned yet</b>
              <span>Your administrator will assign a survey to your account.</span>
            </div>
          )}
        </div>

        <div className="history-section">
          <div className="section-heading">
            <div>
              <h2>My submitted responses</h2>
              <p>Only responses submitted from your account appear here.</p>
            </div>
            <span className="history-count">{responses.length}</span>
          </div>
          {responses.length ? (
            responses.map((response) => (
              <div className="response-card" key={response.id}>
                <div>
                  <b>{response.survey_title || `Survey #${response.survey_id}`}</b>
                  <small>
                    Submitted {formatDateTime(response.completed_at || response.started_at)}
                  </small>
                </div>
                <div className="response-actions">
                  <span className="status-pill completed">{response.status}</span>
                  <button
                    className="link"
                    onClick={() =>
                      setSelectedResponse(selectedResponse?.id === response.id ? null : response)
                    }
                  >
                    Review <Eye size={14} />
                  </button>
                </div>
              </div>
            ))
          ) : (
            <div className="history-empty">
              <ClipboardList size={20} />
              <b>No submitted responses yet</b>
              <span>After you complete a survey, it will appear here.</span>
            </div>
          )}

          {selectedResponse && (
            <div className="review-panel">
              <div className="section-heading">
                <div>
                  <h2>{selectedResponse.survey_title || "Submitted response"}</h2>
                  <p>
                    Answers submitted on{" "}
                    {formatDateTime(selectedResponse.completed_at || selectedResponse.started_at)}
                  </p>
                </div>
                <button className="icon-button" onClick={() => setSelectedResponse(null)}>
                  <X size={16} />
                </button>
              </div>
              {selectedResponse.answers.map((answer) => (
                <div className="review-answer" key={answer.id}>
                  <b>{answer.question_text || `Question ${answer.question_id}`}</b>
                  <span>
                    {Array.isArray(answer.value)
                      ? answer.value.join(", ")
                      : String(answer.value || "Not answered")}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default UserHome;
