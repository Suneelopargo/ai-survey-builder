import React from "react";
import { Sparkles, RefreshCw, WandSparkles, Scissors, ShieldCheck } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { Footer } from "../../components/common/Footer.jsx";

export function Step2Suggestions({
  suggestions,
  selectedSuggestionIds,
  toggleSuggestion,
  selectAllSuggestions,
  onRegenerate,
  onAddSelected,
  onImprove,
  onShorten,
  onCheckDuplicates,
  onBack,
  onNext,
}) {
  return (
    <section className="page">
      <Head
        title="Generated Questions"
        sub="Review all suggestions together and select the questions you want to add."
        action={
          <div className="actions">
            <button className="btn secondary" onClick={selectAllSuggestions}>
              Select all
            </button>
            <button className="btn secondary" onClick={onRegenerate}>
              <RefreshCw size={15} /> Regenerate
            </button>
          </div>
        }
      />
      <div className="ai-grid">
        <div>
          {suggestions.length ? (
            suggestions.map((q) => (
              <label className="suggestion" key={q.id}>
                <input
                  type="checkbox"
                  checked={selectedSuggestionIds.has(q.id)}
                  onChange={() => toggleSuggestion(q.id)}
                />
                <div className="grow">
                  <b>{q.text}</b>
                  <span className="tag">{q.type}</span>
                </div>
              </label>
            ))
          ) : (
            <div className="empty ai-empty">
              <Sparkles size={20} />
              <b>No suggestions to review</b>
              <span>Generate a survey to create a fresh question set.</span>
            </div>
          )}
          {suggestions.length > 0 && (
            <button className="btn primary" onClick={onAddSelected}>
              Add Selected Questions ({selectedSuggestionIds.size})
            </button>
          )}
        </div>
        <div className="ai-card">
          <b>
            <Sparkles size={16} /> Assistant
          </b>
          <p>Use to improve wording, shorten the survey, or check question quality.</p>
          <button onClick={onImprove}>
            <WandSparkles size={14} /> Improve wording
          </button>
          <button onClick={onShorten}>
            <Scissors size={14} /> Shorten survey
          </button>
          <button onClick={onCheckDuplicates}>
            <ShieldCheck size={14} /> Check duplicates
          </button>
        </div>
      </div>
      <Footer back={onBack} next={onNext} />
    </section>
  );
}

export default Step2Suggestions;
