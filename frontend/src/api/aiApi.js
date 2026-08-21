import { api } from "./client.js";

export const aiApi = {
  generateSurvey: (prompt, questionCount = 10, audience = "Customers / Patients", language = "English") =>
    api("/api/ai/generate", {
      method: "POST",
      body: JSON.stringify({ prompt, question_count: questionCount, audience, language }),
    }),

  suggestLogic: (questions) =>
    api("/api/ai/suggest-logic", {
      method: "POST",
      body: JSON.stringify({ questions }),
    }),
};
