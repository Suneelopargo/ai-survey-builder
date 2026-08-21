import React from "react";

export function StatusBreakdown({ data }) {
  const total = Math.max(data.total_surveys, 1);
  return (
    <div className="breakdown">
      <div
        className="donut"
        style={{ "--published": `${(data.published_surveys / total) * 100}%` }}
      >
        <b>{data.total_surveys}</b>
        <span>surveys</span>
      </div>
      <div className="breakdown-list">
        <div>
          <span className="legend-dot published" />
          <span>Published</span>
          <b>{data.published_surveys}</b>
        </div>
        <div>
          <span className="legend-dot draft" />
          <span>Draft</span>
          <b>{data.draft_surveys}</b>
        </div>
        <div>
          <span className="legend-dot archived" />
          <span>Archived</span>
          <b>{Math.max(data.total_surveys - data.published_surveys - data.draft_surveys, 0)}</b>
        </div>
      </div>
    </div>
  );
}

export default StatusBreakdown;
