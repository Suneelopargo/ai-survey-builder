import React from "react";

export function renderText(value) {
  if (value === null || value === undefined) return "";
  if (typeof value === "string" || typeof value === "number") return String(value);
  if (Array.isArray(value)) return value.map(renderText).join(" ");
  if (React.isValidElement(value)) return renderText(value.props.children);
  return "";
}

export function formatDate(dateString) {
  if (!dateString) return "Recently";
  try {
    return new Date(dateString).toLocaleDateString();
  } catch {
    return dateString;
  }
}

export function formatDateTime(dateString) {
  if (!dateString) return "";
  try {
    return new Date(dateString).toLocaleString();
  } catch {
    return dateString;
  }
}
