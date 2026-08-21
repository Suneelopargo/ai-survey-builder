import React from "react";

export function Stat({ label, value, icon, tone }) {
  return (
    <div className={`stat ${tone || ""}`}>
      <span className="stat-icon">{icon}</span>
      <div>
        <small>{label}</small>
        <b>{value}</b>
      </div>
    </div>
  );
}

export default Stat;
