import React, { useState } from "react";
import { Users, Trash2 } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { DataTable } from "../../components/tables/DataTable.jsx";
import { formatDate } from "../../utils/formatters.js";

export function AssignmentsView({
  users = [],
  surveys = [],
  assignments = [],
  error,
  onAssign,
  onUnassign,
}) {
  const [userId, setUserId] = useState("");
  const [surveyId, setSurveyId] = useState("");

  return (
    <section className="page">
      <Head
        title="Assignments"
        sub="Assign published surveys to registered users so they can submit a response."
      />
      <div className="panel">
        <div className="panel-head">
          <div>
            <h3>Assign a survey</h3>
            <p>Only published surveys can be assigned to a respondent.</p>
          </div>
        </div>
        <div className="assign-form">
          <label>
            Registered user
            <select value={userId} onChange={(e) => setUserId(e.target.value)}>
              <option value="">Choose a user</option>
              {users.map((u) => (
                <option key={u.id} value={u.id}>
                  {u.email}
                </option>
              ))}
            </select>
          </label>
          <label>
            Published survey
            <select value={surveyId} onChange={(e) => setSurveyId(e.target.value)}>
              <option value="">Choose a survey</option>
              {surveys.map((s) => (
                <option key={s.id} value={s.id}>
                  {s.title}
                </option>
              ))}
            </select>
          </label>
          <button
            className="btn primary"
            onClick={() => onAssign(userId, surveyId)}
          >
            <Users size={15} /> Assign Survey
          </button>
        </div>
        {error && <p className="error-text">{error}</p>}
        {!surveys.length && (
          <p className="empty compact">
            Publish a survey before you can assign it to a user.
          </p>
        )}
        {!users.length && (
          <p className="empty compact">No registered respondents yet.</p>
        )}
      </div>

      <div className="panel recent-panel">
        <div className="panel-head">
          <div>
            <h3>Current assignments</h3>
            <p>Surveys assigned to respondents, newest first</p>
          </div>
        </div>
        {assignments.length ? (
          <DataTable
            columns={["User", "Survey", "Status", "Assigned", "Actions"]}
          >
            <tbody>
              {assignments.map((a) => (
                <tr key={a.id}>
                  <td>{a.user_email}</td>
                  <td>
                    <b>{a.survey_title}</b>
                  </td>
                  <td>
                    <span className={`status-pill ${a.survey_status.toLowerCase()}`}>
                      {a.survey_status}
                    </span>
                  </td>
                  <td className="muted-cell">{formatDate(a.assigned_at)}</td>
                  <td>
                    <button
                      className="icon-action"
                      title="Remove assignment"
                      onClick={() => onUnassign(a.id)}
                    >
                      <Trash2 size={14} /> Remove
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </DataTable>
        ) : (
          <div className="empty">No surveys assigned yet.</div>
        )}
      </div>
    </section>
  );
}

export default AssignmentsView;
