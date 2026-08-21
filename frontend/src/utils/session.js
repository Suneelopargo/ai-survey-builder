// crypto.randomUUID is only available in secure contexts (HTTPS/localhost); fall back otherwise
export function generateSessionToken() {
  if (typeof crypto !== "undefined" && typeof crypto.randomUUID === "function") {
    return crypto.randomUUID();
  }
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (c) => {
    const r = Math.floor(Math.random() * 16);
    const v = c === "x" ? r : (r & 0x3) | 0x8;
    return v.toString(16);
  });
}

export function getStoredAuthUser() {
  try {
    return JSON.parse(sessionStorage.getItem("auth_user"));
  } catch {
    return null;
  }
}

export function setStoredAuth(token, user) {
  sessionStorage.setItem("access_token", token);
  sessionStorage.setItem("auth_user", JSON.stringify(user));
}

export function clearStoredAuth() {
  sessionStorage.clear();
}
