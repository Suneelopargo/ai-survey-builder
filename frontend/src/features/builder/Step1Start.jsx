import React from "react";
import { Sparkles, WandSparkles, LayoutTemplate, Plus, ArrowRight } from "lucide-react";

export function Step1Start({
  prompt,
  setPrompt,
  loading,
  onGenerate,
  onAddManual,
  onUseTemplate,
}) {
  return (
    <section className="start">
      <div className="hero">
        <div className="hero-icon">
          <WandSparkles size={30} />
        </div>
        <h1>Create a survey with AI</h1>
        <p>Describe what you need and will create a starting point you can edit.</p>
        <textarea
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="Example: Create a 10-question patient satisfaction survey for an outpatient visit. Include wait time, staff behavior, doctor communication and overall satisfaction."
        />
        <div className="prefs">
          <label>
            Questions
            <select defaultValue="10 Questions">
              <option>10 Questions</option>
              <option>5 Questions</option>
              <option>15 Questions</option>
            </select>
          </label>
          <label>
            Audience
            <select defaultValue="Customers / Patients">
              <option>Customers / Patients</option>
              <option>Employees</option>
            </select>
          </label>
          <label>
            Language
            <select defaultValue="English">
              <option>English</option>
              <option>Spanish</option>
              <option>Hindi</option>
            </select>
          </label>
        </div>
        <button
          className="btn primary large"
          disabled={loading}
          onClick={onGenerate}
        >
          <Sparkles size={17} />
          {loading ? "Generating…" : "Generate Survey"}
        </button>
      </div>
      <div className="or">or</div>
      <div className="start-options">
        <button onClick={onGenerate}>
          <Sparkles />
          <div>
            <b>Use AI</b>
            <span>Let suggest your questions</span>
          </div>
          <ArrowRight />
        </button>
        <button onClick={onUseTemplate}>
          <LayoutTemplate />
          <div>
            <b>Use a Template</b>
            <span>Start from a ready-made survey</span>
          </div>
          <ArrowRight />
        </button>
        <button onClick={() => onAddManual()}>
          <Plus />
          <div>
            <b>Start from Scratch</b>
            <span>Build your survey manually</span>
          </div>
          <ArrowRight />
        </button>
      </div>
    </section>
  );
}

export default Step1Start;
