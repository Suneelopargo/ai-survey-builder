import React from "react";
import { BarChart3 } from "lucide-react";
import { Head } from "../../components/common/Head.jsx";
import { DataTable } from "../../components/tables/DataTable.jsx";

export function AnalyticsView({ data }) {
  const metrics = data?.metrics || [];
  const surveys = data?.surveys || [];

  return (
    <section className="page">
      <Head
        title="Analytics"
        sub="Live metrics calculated from stored responses."
      />
      {metrics.length ? (
        <DataTable
          columns={["Survey", "Responses", "Completion rate", "Average rating"]}
        >
          <tbody>
            {metrics.map((m, i) => (
              <tr key={surveys[i]?.id || i}>
                <td>
                  <div className="table-survey">
                    <span>
                      <BarChart3 size={16} />
                    </span>
                    <b>{surveys[i]?.title}</b>
                  </div>
                </td>
                <td>
                  <b>{m.total_responses}</b>
                </td>
                <td>
                  <span className="metric-value">{m.completion_rate}%</span>
                </td>
                <td className="muted-cell">
                  {m.average_rating ? `${m.average_rating} / 10` : "No ratings yet"}
                </td>
              </tr>
            ))}
          </tbody>
        </DataTable>
      ) : (
        <div className="empty">
          Publish a survey and collect responses to see analytics.
        </div>
      )}
    </section>
  );
}

export default AnalyticsView;
