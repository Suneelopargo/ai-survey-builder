import React, { useState } from "react";
import { Plus, ClipboardList, Pencil, Share2, Eye, Trash2, X } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { DataTable } from "../../components/tables/DataTable.jsx";
import { SurveyPreview, renderQuestionPreview } from "../builder/SurveyPreview.jsx";
import { formatDate } from "../../utils/formatters.js";

export function SurveysView({
  surveys,
  onCreate,
  onEdit,
  onChangeStatus,
  onRemove,
}) {
  const [previewSurvey, setPreviewSurvey] = useState(null);

  function publicUrl(survey) {
    return `${window.location.origin}/survey/${survey.public_token}`;
  }

  return (
    <>
      <section className="page">
        <Head
          title="Surveys"
          sub="Manage drafts, published surveys, and sharing."
          action={
            <button className="btn primary" onClick={onCreate}>
              <Plus size={15} /> Create Survey
            </button>
          }
        />
        {surveys.length ? (
          <DataTable columns={["Survey", "Status", "Updated", "Actions"]}>
            <tbody>
              {surveys.map((s) => (
                <tr key={s.id}>
                  <td>
                    <div className="table-survey">
                      <span>
                        <ClipboardList size={16} />
                      </span>
                      <div>
                        <b>{s.title}</b>
                        <small>{s.description || "No description provided"}</small>
                      </div>
                    </div>
                  </td>
                  <td>
                    <span className={`status-pill ${s.status.toLowerCase()}`}>
                      {s.status}
                    </span>
                  </td>
                  <td className="muted-cell">{formatDate(s.updated_at)}</td>
                  <td>
                    <div className="row-actions">
                      <button
                        className="icon-action"
                        title="Edit survey"
                        onClick={() => onEdit(s.id)}
                      >
                        <Pencil size={14} /> Edit
                      </button>
                      {s.status === "PUBLISHED" && (
                        <>
                          <button
                            className="icon-action"
                            title="Copy public survey link"
                            onClick={() => navigator.clipboard?.writeText(publicUrl(s))}
                          >
                            <Share2 size={14} /> Share
                          </button>
                          <button
                            className="icon-action"
                            title="Preview survey"
                            onClick={() => setPreviewSurvey(s)}
                          >
                            <Eye size={14} />
                          </button>
                        </>
                      )}
                      {s.status === "PUBLISHED" ? (
                        <button onClick={() => onChangeStatus(s.id, "unpublish")}>
                          Unpublish
                        </button>
                      ) : (
                        <button onClick={() => onChangeStatus(s.id, "publish")}>
                          Publish
                        </button>
                      )}
                      <button
                        className="icon-action"
                        title="Delete survey"
                        onClick={() => onRemove(s.id)}
                      >
                        <Trash2 size={14} />
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </DataTable>
        ) : (
          <div className="empty">No surveys yet.</div>
        )}
      </section>

      {previewSurvey && (
        <div className="modal" onClick={() => setPreviewSurvey(null)}>
          <div className="modal-box" onClick={(e) => e.stopPropagation()}>
            <div className="modal-head">
              <b>Survey Preview</b>
              <button onClick={() => setPreviewSurvey(null)}>
                <X />
              </button>
            </div>
            <SurveyPreview
              title={previewSurvey.title}
              description={previewSurvey.description}
              questions={previewSurvey.questions}
              renderPreview={renderQuestionPreview}
            />
          </div>
        </div>
      )}
    </>
  );
}

export default SurveysView;
