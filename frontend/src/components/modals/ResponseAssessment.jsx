import React from "react";

export function ResponseAssessment({ assessment }) {
  return (
    <div className="assessment-panel">
      <div className="assessment-head">
        <div className="assessment-score">
          <b>{assessment.score}</b>
          <span>/100 concern score</span>
        </div>
        <button className="btn secondary small no-print" onClick={() => window.print()}>
          Print assessment
        </button>
      </div>
      <span className={`severity-pill ${assessment.severity.toLowerCase()}`}>
        {assessment.severity} severity
      </span>
      <div className="assessment-copy">
        <b>Current status: {assessment.current_status}</b>
        <p>{assessment.summary}</p>
      </div>
      <div className="assessment-columns">
        <div>
          <b>Contributing factors</b>
          {assessment.contributing_factors.map((item, index) => (
            <span key={index}>{item}</span>
          ))}
        </div>
        <div>
          <b>Recommended follow-up</b>
          {assessment.recommended_follow_up.map((item, index) => (
            <span key={index}>{item}</span>
          ))}
        </div>
      </div>
      <small className="assessment-disclaimer">{assessment.disclaimer}</small>
    </div>
  );
}

export default ResponseAssessment;
