import React from "react";
import { Eye, Sparkles, X } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { Stat } from "../../components/common/Stat.jsx";
import { DataTable } from "../../components/tables/DataTable.jsx";
import { AdminLoader } from "../../components/common/AdminLoader.jsx";
import { ResponseAssessment } from "../../components/modals/ResponseAssessment.jsx";
import { formatDateTime } from "../../utils/formatters.js";

export function ResponsesView({
  data,
  selectedResponse,
  setSelectedResponse,
  assessment,
  setAssessment,
  assessmentLoading,
  onAssessResponse,
}) {
  const rows = data?.rows || [];
  const completedCount = rows.filter((r) => r.status === "COMPLETED").length;

  return (
    <section className="page">
      <Head
        title="Responses"
        sub="Responses collected from your published surveys."
      />
      <div className="stats">
        <Stat label="Total Responses" value={rows.length} />
        <Stat label="Completed" value={completedCount} />
      </div>

      {rows.length ? (
        <>
          <DataTable
            columns={["Survey", "Respondent", "Submitted", "Status", "Review"]}
          >
            <tbody>
              {rows.map((r) => (
                <tr key={r.id}>
                  <td>
                    <b>{r.survey_title || `Response #${r.id}`}</b>
                  </td>
                  <td className="muted-cell">
                    {r.user_email || "Anonymous respondent"}
                  </td>
                  <td className="muted-cell">
                    {formatDateTime(r.completed_at || r.started_at)}
                  </td>
                  <td>
                    <span className="status-pill completed">{r.status}</span>
                  </td>
                  <td>
                    <button
                      className="link"
                      onClick={() =>
                        setSelectedResponse(
                          selectedResponse?.id === r.id ? null : r
                        )
                      }
                    >
                      <Eye size={14} />{" "}
                      {selectedResponse?.id === r.id ? "Close" : "View answers"}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </DataTable>

          {selectedResponse && (
            <div className="admin-response-detail">
              <div className="panel-head">
                <div>
                  <h3>{selectedResponse.survey_title || "Response details"}</h3>
                  <p>
                    {selectedResponse.user_email || "Anonymous respondent"} ·{" "}
                    {formatDateTime(
                      selectedResponse.completed_at || selectedResponse.started_at
                    )}
                  </p>
                </div>
                <div className="response-detail-actions">
                  <button
                    className="btn primary small"
                    disabled={assessmentLoading}
                    onClick={() => onAssessResponse(selectedResponse)}
                  >
                    <Sparkles size={14} />
                    {assessmentLoading ? "Assessing…" : "Assess Response"}
                  </button>
                  <button
                    className="icon-button"
                    onClick={() => {
                      setSelectedResponse(null);
                      setAssessment(null);
                    }}
                  >
                    <X size={16} />
                  </button>
                </div>
              </div>

              {assessmentLoading && (
                <AdminLoader label="Comparing response answers…" />
              )}
              {assessment && <ResponseAssessment assessment={assessment} />}

              <div className="answer-list">
                {selectedResponse.answers?.length ? (
                  selectedResponse.answers.map((answer) => (
                    <div className="admin-answer" key={answer.id}>
                      <b>
                        {answer.question_text || `Question ${answer.question_id}`}
                      </b>
                      <span>
                        {Array.isArray(answer.value)
                          ? answer.value.join(", ")
                          : String(answer.value || "Not answered")}
                      </span>
                    </div>
                  ))
                ) : (
                  <div className="empty compact">No answer details available.</div>
                )}
              </div>
            </div>
          )}
        </>
      ) : (
        <div className="empty">No responses yet.</div>
      )}
    </section>
  );
}

export default ResponsesView;
