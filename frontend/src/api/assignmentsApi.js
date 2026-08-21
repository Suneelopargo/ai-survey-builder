import { api } from "./client.js";

export const assignmentsApi = {
  listAssignments: () => api("/api/assignments"),

  assignSurvey: (userId, surveyId) =>
    api("/api/assignments", {
      method: "POST",
      body: JSON.stringify({ user_id: Number(userId), survey_id: Number(surveyId) }),
    }),

  unassignSurvey: (id) =>
    api(`/api/assignments/${id}`, {
      method: "DELETE",
    }),

  getMyAssignedSurveys: () => api("/api/me/assigned-surveys"),
};
