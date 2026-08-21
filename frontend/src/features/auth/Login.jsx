import React, { useState } from "react";
import { Sparkles } from "lucide-react";
import { authApi } from "../../api/authApi.js";
import { setStoredAuth } from "../../utils/session.js";

export function Login({ onLogin }) {
  const [register, setRegister] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(e) {
    e.preventDefault();
    setLoading(true);
    setError("");
    try {
      const result = register
        ? await authApi.register(email, password)
        : await authApi.login(email, password);
      setStoredAuth(result.access_token, result.user);
      onLogin(result.user);
    } catch (err) {
      try {
        setError(JSON.parse(err.message).detail);
      } catch {
        setError("Unable to sign in.");
      }
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="auth-shell">
      <form className="auth-card" onSubmit={submit}>
        <div className="brand">
          <span>
            <Sparkles size={18} />
          </span>
          <b>Survey Builder</b>
        </div>
        <h1>{register ? "Create your account" : "Welcome back"}</h1>
        <p>
          {register
            ? "Register as a survey respondent."
            : "Sign in to manage or complete surveys."}
        </p>
        <label>
          Email
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </label>
        <label>
          Password
          <input
            type="password"
            minLength="8"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </label>
        {error && <p className="error-text">{error}</p>}
        <button className="btn primary full" disabled={loading}>
          {loading ? "Please wait…" : register ? "Register" : "Sign in"}
        </button>
        <button
          type="button"
          className="link"
          onClick={() => setRegister(!register)}
        >
          {register
            ? "Already have an account? Sign in"
            : "Need an account? Register"}
        </button>
      </form>
    </div>
  );
}

export default Login;
