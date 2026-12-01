import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import PublicWorkspace from "./features/demo/PublicWorkspace";

const App = React.lazy(() => import("./App"));
const guestRoute = /^\/(?:demo|workspace)\/?$/.test(window.location.pathname);
import { AppErrorBoundary } from "./components/shared/AppErrorBoundary";
import "./styles.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <AppErrorBoundary>
      <BrowserRouter>
        <React.Suspense fallback={<main className="splash" role="status">Loading Mulyankan…</main>}>
          {guestRoute ? <PublicWorkspace /> : <App />}
        </React.Suspense>
      </BrowserRouter>
    </AppErrorBoundary>
  </React.StrictMode>,
);
