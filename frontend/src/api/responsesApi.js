import { api } from "./client.js";

export const responsesApi = {
  submitPublicResponse: (publicToken, answers, sessionToken) =>
    api(`/api/public/surveys/${publicToken}/responses`, {
      method: "POST",
      body: JSON.stringify({ answers, session_token: sessionToken }),
    }),

  listResponsesForSurvey: (surveyId) => api(`/api/surveys/${surveyId}/responses`),

  listMyResponses: () => api("/api/me/responses"),

  assessResponse: (responseId) =>
    api(`/api/responses/${responseId}/assess`, {
      method: "POST",
      body: JSON.stringify({ response_id: responseId }),
    }),
};
