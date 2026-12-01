import { useState } from "react";
import { ArrowRight, ClipboardCheck, FileText, History, LayoutDashboard, LockKeyhole, RotateCcw, ShieldCheck, ListChecks, Download, BookOpen } from "lucide-react";
import { BrandMark } from "../../components/shared/BrandMark";
import { Overview } from "../dashboard/Overview";
import { StatusBadge } from "../../components/shared/StatusBadge";
import type { Evaluation, Status, Submission } from "../../types";
import { demoRubric } from "./rubric";
import "./guest.css";

type DemoView = "overview" | "submit" | "history" | "report" | "rubric" | "review";
type Scenario = "complete" | "missing" | "ineligible";
const samples: { id: Scenario; title: string; summary: string; status: Status; evidence: string; outcome: string }[] = [
  { id: "complete", title: "Mine water reuse — pilot study", summary: "Fictional proposal for a closed-loop treatment and reuse pilot.", status: "human_review", evidence: "Illustrative fixture: a staged pilot plan, cost breakdown and site-readiness checklist are included. No real site or organisation is represented.", outcome: "Eligible sample; advisory score shown for illustration. Expert review required." },
  { id: "missing", title: "Low-emission haulage — feasibility study", summary: "Fictional proposal with incomplete supporting documentation.", status: "revision", evidence: "Illustrative fixture: proposed energy savings are mentioned, but baseline measurements, partner commitment and a cost breakdown are absent.", outcome: "Evidence incomplete. Advisory score withheld; request supporting documents." },
  { id: "ineligible", title: "Unrelated office equipment purchase", summary: "Fictional purchase request outside the research demonstration scope.", status: "rejected", evidence: "Illustrative fixture: purchase request without a coal R&D research objective or experimental plan.", outcome: "Ineligible sample. No advisory score released." },
];
const submissions: Submission[] = samples.map(s => ({ id: s.id, title: s.title, description: s.summary, status: s.status, created_at: "2026-11-30T00:00:00Z", current_version: 1, submission_type: "synthetic" }));
const illustrativeMark = (maximum: number) => Math.max(0, maximum - 1);
const total = demoRubric.reduce((n,c) => n+c.criteria.reduce((sum,i)=>sum+illustrativeMark(i.maximum),0),0);
const evaluations: Evaluation[] = samples.map(s => ({ id: "demo-"+s.id, submission_id: s.id, total_score: s.id === "complete" ? total : null }));
const statusOf = (submission: Submission): Status => samples.find(s => s.id === submission.id)?.status ?? "pending";
const navigation: { view: DemoView; label: string; icon: typeof LayoutDashboard }[] = [
  { view: "overview", label: "Overview", icon: LayoutDashboard },
  { view: "submit", label: "Sample scrutiny", icon: ClipboardCheck },
  { view: "history", label: "Submission history", icon: History },
  { view: "report", label: "Evaluation report", icon: FileText },
  { view: "rubric", label: "Evaluation framework", icon: ListChecks },
  { view: "review", label: "Expert review", icon: BookOpen },
];

export default function GuestDemo() {
  const [view, setView] = useState<DemoView>("overview");
  const [scenario, setScenario] = useState<Scenario>("complete");
  const [filter, setFilter] = useState<"all" | Scenario>("all");
  const [expanded, setExpanded] = useState<string | null>(null);
  const [decision, setDecision] = useState("revision");
  const [recorded, setRecorded] = useState(false);
  const sample = samples.find(s => s.id === scenario)!;
  const scored = scenario === "complete";
  const navigate = (next: DemoView) => { setView(next); setExpanded(null); };
  const choose = (next: Scenario) => { setScenario(next); setExpanded(null); setRecorded(false); setDecision("revision"); };
  const reset = () => { choose("complete"); setFilter("all"); navigate("overview"); };
  const exportReport = () => {
    const content = ["MULYANKAN — SYNTHETIC DEMO REPORT", "Illustrative local fixture; not an actual model run or decision.", sample.title, sample.outcome, "Advisory score: " + (scored ? total + "/100 (illustrative)" : "Withheld"), sample.evidence, ...demoRubric.map(c => c.name + ": " + (scored ? c.criteria.reduce((n,i)=>n+illustrativeMark(i.maximum),0) : "Withheld") + "/" + c.maximum)].join("\n");
    const url = URL.createObjectURL(new Blob([content], { type: "text/plain;charset=utf-8" }));
    const anchor = document.createElement("a");
    anchor.href = url; anchor.download = "mulyankan-synthetic-demo.txt"; anchor.click();
    window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  };
  return (
    <div className="guest-demo">
      <a className="guest-skip" href="#guest-main">Skip to demo content</a>
      <aside className="guest-sidebar">
        <BrandMark />
        <span className="guest-tag"><ShieldCheck size={14}/> Public demo</span>
        <nav aria-label="Demo navigation">
          {navigation.map(({view: target, label, icon: Icon}) => <button key={target} type="button" className={"nav-button " + (view === target ? "active" : "")} aria-current={view === target ? "page" : undefined} onClick={() => navigate(target)}><Icon size={19}/><span>{label}</span></button>)}
        </nav>
        <div className="guest-sidebar-note"><LockKeyhole size={18}/><strong>Real workspace is protected</strong><p>No account, live data, uploads or production API access in this demo.</p><a href="/">Return to secure sign-in <ArrowRight size={15}/></a></div>
      </aside>
      <main className="guest-main" id="guest-main">
        <header className="guest-header"><div><span className="step-label">MULYANKAN / PUBLIC PREVIEW</span><h2>{navigation.find(n => n.view === view)?.label}</h2></div><button type="button" className="secondary-button" onClick={reset}><RotateCcw size={16}/> Reset demo</button></header>
        <div className="guest-notice" role="note"><ShieldCheck size={19}/><div><strong>Interactive synthetic demo — no login required</strong><p>All proposals, advisory marks and review actions are fictional fixtures. No real model execution or production requests. Changes are temporary and remain in this tab.</p></div></div>
        <div className="guest-body">
          {view === "overview" && <Overview submissions={submissions} evaluations={evaluations} loading={false} statusOf={statusOf} onSubmit={() => navigate("submit")} onHistory={() => navigate("history")}/>}
          {view === "submit" && <section className="panel guest-panel"><span className="step-label">01 / SAMPLE INTAKE</span><h1>Explore the scrutiny workflow</h1><p>Choose a preloaded fictional proposal. This demonstrates how the interface presents screening and evidence outcomes; it does not execute the backend evaluator.</p><fieldset className="guest-choices"><legend>Sample proposal</legend>{samples.map(s => <label className="guest-choice" key={s.id}><input type="radio" name="sample" checked={scenario === s.id} onChange={() => choose(s.id)}/><span><strong>{s.title}</strong><small>{s.summary}</small></span></label>)}</fieldset><div className="guest-actions"><button type="button" className="primary-button" onClick={() => navigate("report")}><ClipboardCheck size={17}/> Run sample scrutiny</button><button type="button" className="secondary-button" onClick={() => navigate("rubric")}>Inspect rubric</button></div></section>}
          {view === "history" && <section className="panel guest-panel"><span className="step-label">SYNTHETIC SUBMISSION REGISTER</span><h1>Submission history</h1><label className="guest-filter">Filter sample outcomes <select value={filter} onChange={e => setFilter(e.target.value as typeof filter)}><option value="all">All proposals</option><option value="complete">Human review</option><option value="missing">Needs revision</option><option value="ineligible">Ineligible</option></select></label><div className="guest-list">{samples.filter(s=>filter === "all" || s.id === filter).map(s => <button className="guest-record" key={s.id} type="button" onClick={() => { choose(s.id); navigate("report"); }}><FileText size={21}/><span><strong>{s.title}</strong><small>DEMO · v1 · {s.summary}</small></span><StatusBadge status={s.status}/><ArrowRight size={16}/></button>)}</div></section>}
          {view === "report" && <div className="page-stack"><section className="panel guest-panel"><span className="step-label">02 / SAMPLE EVALUATION REPORT</span><h1>{sample.title}</h1><p>{sample.summary}</p><div className="guest-report-grid"><div><small>Screening outcome</small><strong>{scenario === "ineligible" ? "Not eligible" : "Sample eligible"}</strong></div><div><small>Advisory score</small><strong>{scored ? total + " / 100" : "Withheld"}</strong></div><div><small>Review state</small><strong>{scored ? "Human review" : scenario === "missing" ? "Needs evidence" : "Stopped"}</strong></div></div><p className="guest-result" role="status">{sample.outcome}</p><h3>Sample source excerpt</h3><p>{sample.evidence}</p><div className="guest-actions"><button type="button" className="secondary-button" onClick={exportReport}><Download size={17}/> Download sample report</button><button type="button" className="primary-button" onClick={() => navigate("review")}>Explore expert review <ArrowRight size={17}/></button></div></section><section className="panel guest-panel"><span className="step-label">CRITERION-LEVEL TRACE</span><h2>Illustrative category and criterion outcomes</h2><p>Marks are fixed demonstration values, not predictions or validated research assessments. Expand any criterion to view its purpose.</p>{demoRubric.map(c => <div className="guest-category" key={c.name}><h3>{c.name} <span>{scored ? c.criteria.reduce((n,i)=>n+illustrativeMark(i.maximum),0) : "—"} / {c.maximum}</span></h3>{c.criteria.map(i => <div className="guest-criterion" key={i.id}><button type="button" aria-expanded={expanded === i.id} onClick={() => setExpanded(expanded === i.id ? null : i.id)}><span>{i.label}</span><strong>{scored ? illustrativeMark(i.maximum) : "—"} / {i.maximum}</strong></button>{expanded === i.id && <div className="guest-detail"><p>{i.description}</p><p>{scored ? "This mark is a fixed synthetic example. No criterion-specific source has been verified." : "No mark released in this sample scenario."}</p></div>}</div>)}</div>)}</section></div>}
          {view === "rubric" && <section className="panel guest-panel"><span className="step-label">RUBRIC V2.0 · REPOSITORY SNAPSHOT</span><h1>23 criteria · 6 categories · 100 points</h1><p>Criterion labels and maximum marks follow the repository's active MoC-ST rubric v2.0. This preview does not evaluate real documents.</p>{demoRubric.map(c => <div className="guest-category" key={c.name}><h3>{c.name} <span>{c.maximum} points</span></h3>{c.criteria.map(i => <div className="guest-criterion" key={i.id}><button type="button" aria-expanded={expanded === i.id} onClick={() => setExpanded(expanded === i.id ? null : i.id)}><span>{i.label}</span><strong>{i.maximum} max</strong></button>{expanded === i.id && <div className="guest-detail">{i.description}</div>}</div>)}</div>)}</section>}
          {view === "review" && <section className="panel guest-panel"><span className="step-label">03 / SIMULATED HUMAN REVIEW</span><h1>Expert decision preview</h1><p>{sample.title} — {sample.outcome}</p><p>Explore the review flow using a fictional recommendation. No reviewer identity is created, no decision is submitted, and no real record is modified.</p><fieldset className="guest-choices"><legend>Illustrative recommendation</legend>{[["revision","Request revision"],["approved","Recommend approval"],["rejected","Recommend rejection"]].map(([value,label])=><label className="guest-choice" key={value}><input type="radio" name="decision" value={value} checked={decision === value} onChange={()=>{setDecision(value);setRecorded(false);}}/>{label}</label>)}</fieldset><div className="guest-actions"><button type="button" className="primary-button" onClick={()=>setRecorded(true)}><ClipboardCheck size={17}/> Preview local recommendation</button><button type="button" className="secondary-button" onClick={()=>navigate("report")}>Return to report</button></div>{recorded && <p className="guest-result" role="status">Local simulation only: {decision === "revision" ? "Request revision" : decision === "approved" ? "Recommend approval" : "Recommend rejection"}. Nothing was sent or saved.</p>}</section>}
        </div>
        <footer className="guest-footer">Mulyankan · Team Algonauts · Public synthetic preview · Real workspace requires sign-in.</footer>
      </main>
    </div>
  );
}
