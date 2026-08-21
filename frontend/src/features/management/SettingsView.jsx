import React from "react";
import { Sparkles } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";

export function SettingsView() {
  return (
    <section className="page">
      <Head
        title="Settings"
        sub="Configure workspace defaults and behavior."
      />
      <div className="settings">
        <label>
          Default thank-you message
          <textarea defaultValue="Thank you for your valuable feedback!" />
        </label>
        <label>
          Default language
          <select defaultValue="English">
            <option>English</option>
            <option>Spanish</option>
            <option>Hindi</option>
          </select>
        </label>
        <div className="tip">
          <Sparkles size={17} />
          <div>
            <b>configuration</b>
            <p>
              requests are routed through the backend. Local mock mode is used when no
              API key is configured.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}

export default SettingsView;
