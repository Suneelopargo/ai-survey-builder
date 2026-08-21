import React, { useState } from "react";
import { GripVertical, Pencil, Copy, Trash2, Check } from "lucide-react";
import { QUESTION_TYPES } from "../../constants/questionTypes.js";

export function QuestionItem({
  q,
  i,
  editingId,
  setEditingId,
  update,
  del,
  duplicate,
  move,
}) {
  const [drag, setDrag] = useState(false);
  const editing = editingId === q.id;

  return (
    <div
      className={`question ${drag ? "dragging" : ""}`}
      draggable={!editing}
      onDragStart={(e) => {
        setDrag(true);
        e.dataTransfer.effectAllowed = "move";
        e.dataTransfer.setData("question-index", String(i));
      }}
      onDragOver={(e) => {
        e.preventDefault();
        e.dataTransfer.dropEffect = "move";
      }}
      onDrop={(e) => {
        e.preventDefault();
        const from = Number(e.dataTransfer.getData("question-index"));
        setDrag(false);
        if (Number.isInteger(from)) move(from, i);
      }}
      onDragEnd={() => setDrag(false)}
    >
      <GripVertical size={17} className="muted" />
      <span className="num">{i + 1}</span>
      <div className="grow">
        {editing ? (
          <div className="edit">
            <label>
              Question
              <input
                autoFocus
                value={q.text}
                onChange={(e) => update(q.id, { text: e.target.value })}
              />
            </label>
            <label>
              Type
              <select
                value={q.type}
                onChange={(e) => update(q.id, { type: e.target.value })}
              >
                {QUESTION_TYPES.map((t) => (
                  <option key={t}>{t}</option>
                ))}
              </select>
            </label>
            {q.options && (
              <label>
                Options
                <input
                  value={q.options.join(", ")}
                  onChange={(e) =>
                    update(q.id, {
                      options: e.target.value.split(",").map((x) => x.trim()),
                    })
                  }
                />
              </label>
            )}
            <label className="required">
              <input
                type="checkbox"
                checked={q.required}
                onChange={(e) => update(q.id, { required: e.target.checked })}
              />{" "}
              Required
            </label>
            <button
              className="btn primary small"
              onClick={() => setEditingId(null)}
            >
              <Check size={13} /> Done
            </button>
          </div>
        ) : (
          <>
            <div className="qline">
              <b>{q.text}</b>
              <span className="tag">{q.type}</span>
            </div>
            {q.required && <small>Required</small>}
          </>
        )}
      </div>
      {!editing && (
        <div className="qactions">
          <button onClick={() => setEditingId(q.id)} title="Edit question">
            <Pencil size={15} />
          </button>
          <button onClick={() => duplicate(q)} title="Duplicate question">
            <Copy size={15} />
          </button>
          <button onClick={() => del(q.id)} title="Delete question">
            <Trash2 size={15} />
          </button>
        </div>
      )}
    </div>
  );
}

export default QuestionItem;
