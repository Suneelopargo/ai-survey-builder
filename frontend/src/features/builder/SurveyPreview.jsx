import React from "react";
import { Sparkles } from "lucide-react";

export function renderQuestionPreview(q) {
  if (q.type === "Rating") return <div className="stars">★★★★★</div>;
  if (q.type === "Paragraph") return <div className="fake tall">Your answer...</div>;
  if (["Short Text", "Number", "Date"].includes(q.type))
    return <div className="fake">Your answer...</div>;
  return (
    <div className="choices">
      {(q.options || ["Option 1", "Option 2", "Option 3"]).map((o) => (
        <div key={o}>◯ {o}</div>
      ))}
    </div>
  );
}

export function SurveyPreview({
  title,
  description,
  questions,
  renderPreview = renderQuestionPreview,
}) {
  return (
    <div className="preview">
      <small>
        <Sparkles size={13} /> Survey Preview
      </small>
      <h3>{title}</h3>
      <p>{description}</p>
      {questions.slice(0, 7).map((q, i) => (
        <div className="pq" key={q.id || i}>
          <b>
            {i + 1}. {q.text}
            {q.required && <em>*</em>}
          </b>
          {renderPreview(q)}
        </div>
      ))}
      <button className="btn primary full" type="button">
        Submit Survey
      </button>
    </div>
  );
}

export default SurveyPreview;
