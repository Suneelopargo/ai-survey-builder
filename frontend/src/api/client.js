const API_URL = (import.meta.env.VITE_API_URL || "").replace(/\/$/, "");

export const api = async (path, options = {}) => {
  const token = sessionStorage.getItem("access_token");
  const res = await fetch(`${API_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...(options.headers || {}),
    },
    ...options,
  });

  if (!res.ok) {
    const errorText = await res.text();
    throw new Error(errorText);
  }

  // Handle streaming/empty responses if needed
  const contentType = res.headers.get("content-type");
  if (contentType && contentType.includes("application/json")) {
    return res.json();
  }
  return res;
};

export default api;
