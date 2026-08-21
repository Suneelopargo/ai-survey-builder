import React from "react";
import {
  Plus,
  GripVertical,
  Sparkles,
  WandSparkles,
  Scissors,
  ShieldCheck,
  GitBranch,
  Languages,
} from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { Footer } from "../../components/common/Footer.jsx";
import { QuestionItem } from "./QuestionItem.jsx";
import { QUESTION_TYPES } from "../../constants/questionTypes.js";

export function Step3Design({
  questions,
  editingId,
  setEditingId,
  updateQuestion,
  deleteQuestion,
  duplicateQuestion,
  moveQuestion,
  onAddManual,
  onImprove,
  onShorten,
  onCheckBias,
  onSuggestLogic,
  onBack,
  onNext,
}) {
  return (
    <section className="page">
      <Head
        title="Design Survey"
        sub="Drag and drop to reorder. Click a question to edit."
        action={
          <button className="btn primary" onClick={() => onAddManual()}>
            <Plus size={15} /> Add Question
          </button>
        }
      />
      <div className="builder">
        <div className="types">
          <b>Question Types</b>
          <small>Click to add</small>
          {QUESTION_TYPES.map((t) => (
            <button key={t} onClick={() => onAddManual(t)}>
              <GripVertical size={13} />
              {t}
            </button>
          ))}
        </div>
        <div className="questions">
          {questions.map((q, i) => (
            <QuestionItem
              key={q.id}
              q={q}
              i={i}
              editingId={editingId}
              setEditingId={setEditingId}
              update={updateQuestion}
              del={deleteQuestion}
              duplicate={duplicateQuestion}
              move={moveQuestion}
            />
          ))}
          <button className="drop" onClick={() => onAddManual()}>
            <Plus size={15} /> Add New Question Here
          </button>
        </div>
        <div className="ai-card">
          <b>
            <Sparkles size={16} /> Actions
          </b>
          <button onClick={onImprove}>
            <WandSparkles size={14} /> Improve Survey
          </button>
          <button onClick={onShorten}>
            <Scissors size={14} /> Shorten Survey
          </button>
          <button onClick={onCheckBias}>
            <ShieldCheck size={14} /> Check Bias
          </button>
          <button onClick={onSuggestLogic}>
            <GitBranch size={14} /> Suggest Logic
          </button>
          <button type="button">
            <Languages size={14} /> Translate
          </button>
        </div>
      </div>
      <Footer back={onBack} next={onNext} />
    </section>
  );
}

export default Step3Design;
