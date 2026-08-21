import React, { useState } from "react";
import { getStoredAuthUser, clearStoredAuth } from "./utils/session.js";
import { PublicSurvey } from "./features/public/PublicSurvey.jsx";
import { Login } from "./features/auth/Login.jsx";
import { UserHome } from "./features/respondent/UserHome.jsx";
import { AdminApp } from "./features/builder/AdminApp.jsx";

export function App() {
  const routeToken = window.location.pathname.match(/^\/survey\/([^/]+)/)?.[1];
  const [auth, setAuth] = useState(getStoredAuthUser);

  if (routeToken) {
    return <PublicSurvey token={routeToken} />;
  }

  if (!auth) {
    return <Login onLogin={setAuth} />;
  }

  if (auth.role !== "ADMIN") {
    return (
      <UserHome
        onLogout={() => {
          clearStoredAuth();
          setAuth(null);
        }}
      />
    );
  }

  return (
    <AdminApp
      auth={auth}
      onLogout={() => {
        clearStoredAuth();
        setAuth(null);
      }}
    />
  );
}

export default App;
