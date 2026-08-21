import React, { useState } from "react";

export function ResponseChart({ points = [] }) {
  const [active, setActive] = useState(null);
  const now = new Date();
  const year = now.getFullYear();
  const month = now.getMonth();
  const daysInMonth = new Date(year, month + 1, 0).getDate();

  const byDate = new Map(points.map((point) => [point.date, point]));
  const monthPoints = Array.from({ length: daysInMonth }, (_, index) => {
    const date = `${year}-${String(month + 1).padStart(2, "0")}-${String(index + 1).padStart(2, "0")}`;
    return {
      date,
      count: byDate.get(date)?.count || 0,
      respondents: byDate.get(date)?.respondents || [],
    };
  });

  const max = Math.max(...monthPoints.map((point) => point.count), 1);
  const width = 620,
    height = 190,
    padding = 22,
    barGap = 3,
    barWidth = (width - padding * 2) / daysInMonth - barGap;

  return (
    <div className="chart-wrap chart-interactive">
      <svg viewBox={`0 0 ${width} ${height}`} role="img" aria-label="Current month responses by day">
        <line
          x1={padding}
          y1={height - padding}
          x2={width - padding}
          y2={height - padding}
          stroke="#e8e3ef"
        />
        {monthPoints.map((point, index) => {
          const barHeight = point.count ? Math.max(7, (point.count / max) * (height - padding * 2)) : 2;
          const x = padding + index * ((width - padding * 2) / daysInMonth) + barGap / 2;
          const y = height - padding - barHeight;
          return (
            <g
              key={point.date}
              onMouseEnter={() => setActive(index)}
              onMouseLeave={() => setActive(null)}
              onFocus={() => setActive(index)}
              tabIndex="0"
            >
              <rect
                className={active === index ? "chart-bar active" : "chart-bar"}
                x={x}
                y={y}
                width={barWidth}
                height={barHeight}
                rx="3"
              />
              <title>
                {point.date}: {point.count} response{point.count === 1 ? "" : "s"}
              </title>
            </g>
          );
        })}
      </svg>
      {active !== null && (
        <div className="chart-tooltip">
          <b>
            {new Date(`${monthPoints[active].date}T00:00:00`).toLocaleDateString(undefined, {
              month: "short",
              day: "numeric",
              year: "numeric",
            })}
          </b>
          <span>
            {monthPoints[active].count} {monthPoints[active].count === 1 ? "response" : "responses"}
          </span>
          {monthPoints[active].respondents.length ? (
            monthPoints[active].respondents.map((respondent, index) => (
              <small key={`${respondent}-${index}`}>{respondent}</small>
            ))
          ) : (
            <small>No responses on this date</small>
          )}
        </div>
      )}
      <div className="chart-labels month-labels">
        <span>1</span>
        <span>10</span>
        <span>20</span>
        <span>{daysInMonth}</span>
      </div>
    </div>
  );
}

export default ResponseChart;
