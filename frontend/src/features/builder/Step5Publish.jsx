import React from "react";
import { ChevronLeft, Send } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { Toggle } from "../../components/common/Toggle.jsx";
import { SurveyPreview, renderQuestionPreview } from "./SurveyPreview.jsx";

export function Step5Publish({
  title,
  setTitle,
  description,
  setDescription,
  settings,
  setSettings,
  questions,
  loading,
  onSavePublish,
  onBack,
}) {
  return (
    <section className="page">
      <Head
        title="Settings & Publish"
        sub="Configure the survey and preview it before publishing."
      />
      <div className="publish">
        <div className="settings">
          <label>
            Survey Title
            <input value={title} onChange={(e) => setTitle(e.target.value)} />
          </label>
          <label>
            Description
            <textarea
              value={description}
              onChange={(e) => setDescription(e.target.value)}
            />
          </label>
          <div className="toggle-row">
            <Toggle
              label="Anonymous Responses"
              on={settings.anonymous_responses}
              setOn={(v) => setSettings({ ...settings, anonymous_responses: v })}
            />
            <Toggle
              label="Multiple Responses"
              on={settings.allow_multiple_responses}
              setOn={(v) =>
                setSettings({ ...settings, allow_multiple_responses: v })
              }
            />
            <Toggle
              label="Progress Bar"
              on={settings.show_progress_bar}
              setOn={(v) => setSettings({ ...settings, show_progress_bar: v })}
            />
          </div>
          <label>
            Thank You Message
            <textarea
              value={settings.thank_you_message}
              onChange={(e) =>
                setSettings({ ...settings, thank_you_message: e.target.value })
              }
            />
          </label>
        </div>
        <SurveyPreview
          title={title}
          description={description}
          questions={questions}
          renderPreview={renderQuestionPreview}
        />
      </div>
      <div className="footer">
        <button className="btn secondary" onClick={onBack}>
          <ChevronLeft /> Back
        </button>
        <button
          className="btn primary large"
          disabled={loading}
          onClick={onSavePublish}
        >
          <Send size={16} /> {loading ? "Publishing…" : "Publish Survey"}
        </button>
      </div>
    </section>
  );
}

export default Step5Publish;
