import { api } from "./client.js";

export const authApi = {
  register: (email, password) =>
    api("/api/auth/register", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  login: (email, password) =>
    api("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  getMe: () => api("/api/auth/me"),

  listUsers: () => api("/api/auth/users"),

  createUser: (email, password) =>
    api("/api/auth/users", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),
};
