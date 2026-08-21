import React, { useEffect, useState } from "react";
import { AdminLoader } from "../../components/common/AdminLoader.jsx";
import { DashboardView } from "./DashboardView.jsx";
import { SurveysView } from "./SurveysView.jsx";
import { ResponsesView } from "./ResponsesView.jsx";
import { AnalyticsView } from "./AnalyticsView.jsx";
import { TemplatesView } from "./TemplatesView.jsx";
import { AssignmentsView } from "./AssignmentsView.jsx";
import { SettingsView } from "./SettingsView.jsx";

import { surveysApi } from "../../api/surveysApi.js";
import { authApi } from "../../api/authApi.js";
import { assignmentsApi } from "../../api/assignmentsApi.js";
import { responsesApi } from "../../api/responsesApi.js";
import { analyticsApi } from "../../api/analyticsApi.js";

export function ManagementPage({
  page,
  authEmail,
  onNavigate,
  onCreate,
  onEdit,
}) {
  const [surveys, setSurveys] = useState([]);
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [selectedResponse, setSelectedResponse] = useState(null);
  const [assessment, setAssessment] = useState(null);
  const [assessmentLoading, setAssessmentLoading] = useState(false);
  const [assignError, setAssignError] = useState("");

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      setError("");
      try {
        if (page === "dashboard") {
          setData(await analyticsApi.getDashboard());
        } else if (page === "surveys") {
          setSurveys(await surveysApi.listSurveys());
        } else if (page === "responses") {
          const list = await surveysApi.listSurveys();
          const rows = (
            await Promise.all(list.map((s) => responsesApi.listResponsesForSurvey(s.id)))
          ).flat();
          setData({ surveys: list, rows });
        } else if (page === "analytics") {
          const list = await surveysApi.listSurveys();
          const metrics = await Promise.all(
            list.map((s) => analyticsApi.getSurveyAnalytics(s.id))
          );
          setData({ surveys: list, metrics });
        } else if (page === "assignments") {
          const [users, list, assignments] = await Promise.all([
            authApi.listUsers(),
            surveysApi.listSurveys(),
            assignmentsApi.listAssignments(),
          ]);
          setData({
            users,
            surveys: list.filter((s) => s.status === "PUBLISHED"),
            assignments,
          });
        }
      } catch (e) {
        setError("Unable to load this page.");
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [page]);

  async function changeStatus(id, action) {
    setLoading(true);
    try {
      if (action === "publish") await surveysApi.publishSurvey(id);
      else if (action === "unpublish") await surveysApi.unpublishSurvey(id);
      else if (action === "archive") await surveysApi.archiveSurvey(id);
      setSurveys(await surveysApi.listSurveys());
    } catch (e) {
      setError("Unable to update survey.");
    } finally {
      setLoading(false);
    }
  }

  async function assignSurvey(userId, surveyId) {
    setAssignError("");
    if (!userId || !surveyId) {
      setAssignError("Choose both a user and a survey.");
      return;
    }
    try {
      const assignment = await assignmentsApi.assignSurvey(userId, surveyId);
      setData((previous) => ({
        ...previous,
        assignments: [
          assignment,
          ...previous.assignments.filter((a) => a.id !== assignment.id),
        ],
      }));
    } catch (e) {
      try {
        setAssignError(JSON.parse(e.message).detail);
      } catch {
        setAssignError("Unable to assign this survey.");
      }
    }
  }

  async function unassignSurvey(id) {
    setData((previous) => ({
      ...previous,
      assignments: previous.assignments.filter((a) => a.id !== id),
    }));
    try {
      await assignmentsApi.unassignSurvey(id);
    } catch (e) {
      setAssignError("Unable to remove this assignment.");
    }
  }

  async function removeSurvey(id) {
    if (!window.confirm("Delete this survey?")) return;
    setLoading(true);
    try {
      await surveysApi.deleteSurvey(id);
      setSurveys((p) => p.filter((s) => s.id !== id));
    } catch (e) {
      setError("Unable to delete survey.");
    } finally {
      setLoading(false);
    }
  }

  async function useTemplate(template) {
    setLoading(true);
    try {
      const created = await surveysApi.createSurvey({
        title: template.title,
        description: template.description,
        questions: template.questions,
        sections: [],
      });
      setSurveys((previous) => [created, ...previous]);
      if (onEdit) onEdit(created.id);
    } catch (e) {
      setError("Unable to create survey from this template.");
    } finally {
      setLoading(false);
    }
  }

  async function assessResponse(response) {
    setSelectedResponse(response);
    setAssessment(null);
    setAssessmentLoading(true);
    try {
      setAssessment(await responsesApi.assessResponse(response.id));
    } catch (e) {
      setError("Unable to assess this response.");
    } finally {
      setAssessmentLoading(false);
    }
  }

  useEffect(() => {
    if (page === "responses" && selectedResponse) {
      assessResponse(selectedResponse);
    }
  }, [selectedResponse?.id, page]);

  if (error)
    return (
      <section className="page">
        <div className="empty">{error}</div>
      </section>
    );

  if (loading)
    return (
      <section className="page">
        <AdminLoader label="Loading workspace data…" />
      </section>
    );

  if (page === "dashboard") {
    return (
      <DashboardView
        data={data}
        authEmail={authEmail}
        onCreate={onCreate}
        onNavigate={onNavigate}
      />
    );
  }

  if (page === "surveys") {
    return (
      <SurveysView
        surveys={surveys}
        onCreate={onCreate}
        onEdit={onEdit}
        onChangeStatus={changeStatus}
        onRemove={removeSurvey}
      />
    );
  }

  if (page === "responses") {
    return (
      <ResponsesView
        data={data}
        selectedResponse={selectedResponse}
        setSelectedResponse={setSelectedResponse}
        assessment={assessment}
        setAssessment={setAssessment}
        assessmentLoading={assessmentLoading}
        onAssessResponse={assessResponse}
      />
    );
  }

  if (page === "analytics") {
    return <AnalyticsView data={data} />;
  }

  if (page === "templates") {
    return <TemplatesView onUseTemplate={useTemplate} />;
  }

  if (page === "assignments") {
    return (
      <AssignmentsView
        users={data?.users || []}
        surveys={data?.surveys || []}
        assignments={data?.assignments || []}
        error={assignError}
        onAssign={assignSurvey}
        onUnassign={unassignSurvey}
      />
    );
  }

  return <SettingsView />;
}

export default ManagementPage;
