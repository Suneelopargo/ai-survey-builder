import React from "react";

export function PublicQuestionControl({ question, value, onChange, disabled }) {
  if (question.type === "Section / Page") {
    return (
      <div className="public-section-break">
        <span>{question.text}</span>
      </div>
    );
  }
  if (question.type === "Paragraph") {
    return (
      <textarea
        disabled={disabled}
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      />
    );
  }
  if (["Single Choice", "Dropdown", "Yes / No"].includes(question.type)) {
    return (
      <select
        disabled={disabled}
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      >
        <option value="">Choose an answer</option>
        {(question.options || []).map((option) => (
          <option key={option} value={option}>
            {option}
          </option>
        ))}
      </select>
    );
  }
  if (question.type === "Multiple Choice") {
    return (
      <div className="public-checkboxes">
        {(question.options || []).map((option) => (
          <label key={option}>
            <input
              disabled={disabled}
              type="checkbox"
              checked={Array.isArray(value) && value.includes(option)}
              onChange={(e) =>
                onChange(
                  e.target.checked
                    ? [...(value || []), option]
                    : (value || []).filter((item) => item !== option)
                )
              }
            />
            {option}
          </label>
        ))}
      </div>
    );
  }
  if (["Rating", "Number", "Net Promoter Score"].includes(question.type)) {
    return (
      <input
        disabled={disabled}
        type="number"
        min={question.type === "Net Promoter Score" ? 0 : 1}
        max={question.type === "Net Promoter Score" ? 10 : 5}
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      />
    );
  }
  if (question.type === "Date") {
    return (
      <input
        disabled={disabled}
        type="date"
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      />
    );
  }
  if (question.type === "Date Time") {
    return (
      <input
        disabled={disabled}
        type="datetime-local"
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      />
    );
  }
  if (question.type === "Email") {
    return (
      <input
        disabled={disabled}
        type="email"
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      />
    );
  }
  if (question.type === "Phone") {
    return (
      <input
        disabled={disabled}
        type="tel"
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      />
    );
  }
  if (question.type === "File Upload") {
    return (
      <input
        disabled={disabled}
        type="file"
        onChange={(e) => onChange(e.target.files?.[0]?.name || "")}
      />
    );
  }
  if (question.type === "Matrix / Likert") {
    return (
      <select
        disabled={disabled}
        value={value || ""}
        onChange={(e) => onChange(e.target.value)}
      >
        <option value="">Choose an answer</option>
        {(
          question.options || [
            "Strongly Disagree",
            "Disagree",
            "Neutral",
            "Agree",
            "Strongly Agree",
          ]
        ).map((option) => (
          <option key={option} value={option}>
            {option}
          </option>
        ))}
      </select>
    );
  }
  return (
    <input
      disabled={disabled}
      type="text"
      value={value || ""}
      onChange={(e) => onChange(e.target.value)}
    />
  );
}

export default PublicQuestionControl;
