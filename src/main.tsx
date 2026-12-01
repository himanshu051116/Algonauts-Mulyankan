import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import GuestDemo from "./features/demo/GuestDemo";

const App = React.lazy(() => import("./App"));
const guestRoute = /^\/demo\/?$/.test(window.location.pathname) && import.meta.env.VITE_GUEST_ACCESS_ENABLED !== "true";
import { AppErrorBoundary } from "./components/shared/AppErrorBoundary";
import "./styles.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <AppErrorBoundary>
      <BrowserRouter>
        <React.Suspense fallback={<main className="splash" role="status">Loading Mulyankan…</main>}>
          {guestRoute ? <GuestDemo /> : <App />}
        </React.Suspense>
      </BrowserRouter>
    </AppErrorBoundary>
  </React.StrictMode>,
);
