import React from "react";
import { Plus } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { TEMPLATE_LIBRARY } from "../../constants/templates.js";

export function TemplatesView({ onUseTemplate }) {
  return (
    <section className="page">
      <Head
        title="Template Library"
        sub="Start faster with a reusable survey structure."
      />
      <div className="template-grid">
        {TEMPLATE_LIBRARY.map((template) => (
          <div className="template" key={template.title}>
            <span className="template-kicker">{template.category}</span>
            <b>{template.title}</b>
            <p>{template.description}</p>
            <button
              className="btn secondary"
              onClick={() => onUseTemplate(template)}
            >
              <Plus size={14} /> Use Template
            </button>
          </div>
        ))}
      </div>
    </section>
  );
}

export default TemplatesView;
