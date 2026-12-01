import { useState } from "react";
import { WorkspaceShell } from "../../components/layout/WorkspaceShell";
import { Overview } from "../dashboard/Overview";
import { SubmissionStudio } from "../proposals/SubmissionStudio";
import { SubmissionHistory } from "../proposals/SubmissionHistory";
import { ReportModal } from "../reviews/ReportModal";
import type { Evaluation, EvaluationReview, Status, Submission, View } from "../../types";
import "./public-workspace.css";

const noSubmissions: Submission[] = [];
const noEvaluations: Evaluation[] = [];
const evaluationMap = new Map<string, Evaluation>();
const reviewMap = new Map<string, EvaluationReview[]>();
const statusOf = (): Status => "pending";
const noAction = async () => {};
const reportTemplate: Submission = { id: "public-blank-report", title: "Evaluation report", description: "Blank report interface — no proposal or score loaded.", status: "pending" };

export default function PublicWorkspace() {
  const requested = new URLSearchParams(window.location.search).get("view");
  const [view, setView] = useState<View>(requested === "submit" || requested === "history" ? requested : "overview");
  const [reportOpen, setReportOpen] = useState(requested === "report");
  const navigate = (next: View) => {
    if (["overview", "submit", "history"].includes(next)) setView(next);
  };
  return (
    <WorkspaceShell session={null} userRole="public" view={view} submissionCount={0}
      refreshing={false} lastUpdated={null} onRefresh={() => {}} onNavigate={navigate}
      onOpenReport={() => setReportOpen(true)}>
      <div className="alert info workspace-alert public-access-notice" role="note">
        <span><strong>Public read-only workspace.</strong> Explore the real Mulyankan interface. Private records, uploads, scoring and review actions require sign-in.</span>
        <a href="/review.html">Reviewer guide &amp; evidence</a>
        <a href="/">Sign in to use features</a>
      </div>
      {view === "overview" && <Overview publicPreview submissions={noSubmissions} evaluations={noEvaluations} loading={false} statusOf={statusOf} onSubmit={() => navigate("submit")} onHistory={() => navigate("history")}/>}
      {view === "submit" && <SubmissionStudio publicPreview onComplete={noAction}/>}
      {view === "history" && <SubmissionHistory publicPreview userId="" userRole="public" submissions={noSubmissions} evaluationMap={evaluationMap} reviewMap={reviewMap} assignments={[]} loading={false} statusOf={statusOf} onReviewSaved={noAction} onOpenReport={() => setReportOpen(true)}/>}
      {reportOpen && <ReportModal publicPreview userId="" userRole="public" submission={reportTemplate} reviews={[]} assignments={[]} status="pending" onReviewSaved={noAction} onClose={() => setReportOpen(false)}/>}
    </WorkspaceShell>
  );
}
