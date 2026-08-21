import React from "react";

export function AdminLoader({ label = "Loading…" }) {
  return (
    <div className="admin-loader" role="status" aria-live="polite">
      <span className="progress-spinner" />
      <div>
        <b>{label}</b>
        <small>Please wait while we finish this request.</small>
      </div>
    </div>
  );
}

export default AdminLoader;
