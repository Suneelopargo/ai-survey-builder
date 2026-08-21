import React from "react";
import { Sparkles, Trash2, Plus } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { Footer } from "../../components/common/Footer.jsx";

export function Step4Logic({
  questions,
  logicRules,
  setLogicRules,
  loading,
  onSuggestLogic,
  onAddLogicRule,
  onBack,
  onNext,
}) {
  return (
    <section className="page">
      <Head
        title="Logic & Branching"
        sub="Review suggestions, change any value, or add your own rules."
        action={
          <button
            className="btn secondary"
            disabled={loading}
            onClick={onSuggestLogic}
          >
            <Sparkles size={15} /> {loading ? "Suggesting…" : "Auto Suggest Logic"}
          </button>
        }
      />
      <div className="logic">
        {logicRules.length ? (
          logicRules.map((rule, index) => (
            <div className="logic-rule" key={index}>
              <b>IF</b>
              <select
                value={rule.if_question_index}
                onChange={(e) =>
                  setLogicRules((p) =>
                    p.map((x, i) =>
                      i === index ? { ...x, if_question_index: Number(e.target.value) } : x
                    )
                  )
                }
              >
                {questions.map((q, i) => (
                  <option key={q.id} value={i}>
                    {q.text}
                  </option>
                ))}
              </select>
              <select
                value={rule.condition}
                onChange={(e) =>
                  setLogicRules((p) =>
                    p.map((x, i) =>
                      i === index ? { ...x, condition: e.target.value } : x
                    )
                  )
                }
              >
                <option>is</option>
                <option>is not</option>
              </select>
              <input
                value={rule.value}
                onChange={(e) =>
                  setLogicRules((p) =>
                    p.map((x, i) => (i === index ? { ...x, value: e.target.value } : x))
                  )
                }
              />
              <b>THEN SHOW</b>
              <select
                value={rule.then_question_index}
                onChange={(e) =>
                  setLogicRules((p) =>
                    p.map((x, i) =>
                      i === index ? { ...x, then_question_index: Number(e.target.value) } : x
                    )
                  )
                }
              >
                {questions.map((q, i) => (
                  <option key={q.id} value={i}>
                    {q.text}
                  </option>
                ))}
              </select>
              <button
                className="icon-button"
                aria-label="Remove logic rule"
                onClick={() => setLogicRules((p) => p.filter((_, i) => i !== index))}
              >
                <Trash2 size={16} />
              </button>
            </div>
          ))
        ) : (
          <p>No logic rules yet. Use Auto Suggest Logic to let find useful branches.</p>
        )}
        <button className="btn secondary" onClick={onAddLogicRule}>
          <Plus size={15} /> Add New Rule
        </button>
      </div>
      <div className="tip">
        <Sparkles size={17} />
        <div>
          <b>Logic Tip</b>
          <p>
            suggestions are editable. Check each condition and target question before
            publishing.
          </p>
        </div>
      </div>
      <Footer back={onBack} next={onNext} />
    </section>
  );
}

export default Step4Logic;
