import React from "react";
import { Plus, ClipboardList, Check, BarChart3, Sparkles, ChevronRight } from "lucide-react";
import { Stat } from "../../components/common/Stat.jsx";
import { ResponseChart } from "../../components/charts/ResponseChart.jsx";
import { StatusBreakdown } from "../../components/charts/StatusBreakdown.jsx";

export function DashboardView({ data, authEmail, onCreate, onNavigate }) {
  const userGreeting = authEmail ? authEmail.split("@")[0] : "Admin";

  return (
    <section className="page dashboard-page">
      <div className="dashboard-hero">
        <div>
          <span className="eyebrow">Workspace overview</span>
          <h1>Good morning, {userGreeting}</h1>
          <p>
            Track survey health, response momentum, and the work that needs your attention.
          </p>
        </div>
        <button className="btn primary large" onClick={onCreate}>
          <Plus size={17} /> Create Survey
        </button>
      </div>

      {data ? (
        <>
          <div className="stats">
            <Stat
              label="Total Surveys"
              value={data.total_surveys}
              icon={<ClipboardList />}
              tone="violet"
            />
            <Stat
              label="Published"
              value={data.published_surveys}
              icon={<Check />}
              tone="green"
            />
            <Stat
              label="Total Responses"
              value={data.total_responses}
              icon={<BarChart3 />}
              tone="blue"
            />
            <Stat
              label="Completion Rate"
              value={`${data.completion_rate}%`}
              icon={<Sparkles />}
              tone="amber"
            />
          </div>
          <div className="dashboard-grid">
            <div className="panel chart-panel">
              <div className="panel-head">
                <div>
                  <h3>Current month responses</h3>
                  <p>
                    Daily submissions for{" "}
                    {new Date().toLocaleDateString(undefined, {
                      month: "long",
                      year: "numeric",
                    })}
                  </p>
                </div>
                <span className="panel-meta">{data.total_responses} total</span>
              </div>
              <ResponseChart points={data.responses_by_day} />
            </div>
            <div className="panel">
              <div className="panel-head">
                <div>
                  <h3>Survey status</h3>
                  <p>Current portfolio mix</p>
                </div>
              </div>
              <StatusBreakdown data={data} />
            </div>
          </div>
          <div className="panel recent-panel">
            <div className="panel-head">
              <div>
                <h3>Recent surveys</h3>
                <p>Your latest survey work, newest first</p>
              </div>
              <button className="link" onClick={() => onNavigate("surveys")}>
                View all <ChevronRight size={14} />
              </button>
            </div>
            {data.recent_surveys?.length ? (
              data.recent_surveys.map((s) => (
                <div className="list-row" key={s.id}>
                  <div className="survey-mark">
                    <span>
                      <ClipboardList size={16} />
                    </span>
                    <div>
                      <b>{s.title}</b>
                      <small>{s.description || "No description provided"}</small>
                    </div>
                  </div>
                  <span className={`status-pill ${s.status.toLowerCase()}`}>
                    {s.status}
                  </span>
                </div>
              ))
            ) : (
              <div className="empty compact">
                <ClipboardList size={20} />
                <b>No surveys yet</b>
                <span>Create your first survey to start collecting insight.</span>
              </div>
            )}
          </div>
        </>
      ) : (
        <div className="loading-state">
          <div className="loading-bar" />
          <div className="loading-bar short" />
        </div>
      )}
    </section>
  );
}

export default DashboardView;
