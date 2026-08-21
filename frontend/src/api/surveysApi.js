import { api } from "./client.js";

export const surveysApi = {
  listSurveys: () => api("/api/surveys"),

  getSurvey: (id) => api(`/api/surveys/${id}`),

  createSurvey: (payload) =>
    api("/api/surveys", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  updateSurvey: (id, payload) =>
    api(`/api/surveys/${id}`, {
      method: "PUT",
      body: JSON.stringify(payload),
    }),

  deleteSurvey: (id) =>
    api(`/api/surveys/${id}`, {
      method: "DELETE",
    }),

  publishSurvey: (id) =>
    api(`/api/surveys/${id}/publish`, {
      method: "POST",
    }),

  unpublishSurvey: (id) =>
    api(`/api/surveys/${id}/unpublish`, {
      method: "POST",
    }),

  archiveSurvey: (id) =>
    api(`/api/surveys/${id}/archive`, {
      method: "POST",
    }),

  getPublicSurvey: (token) => api(`/api/public/surveys/${token}`),
};
