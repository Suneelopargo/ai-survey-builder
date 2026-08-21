import React from "react";

export function Toggle({ label, on, setOn }) {
  return (
    <label className="toggle">
      <span>{label}</span>
      <button
        type="button"
        className={on ? "switch on" : "switch"}
        onClick={() => setOn(!on)}
      >
        <i />
      </button>
    </label>
  );
}

export default Toggle;
