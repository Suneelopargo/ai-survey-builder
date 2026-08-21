import { api } from "./client.js";

export const analyticsApi = {
  getDashboard: () => api("/api/dashboard"),

  getSurveyAnalytics: (surveyId) => api(`/api/surveys/${surveyId}/analytics`),
};
