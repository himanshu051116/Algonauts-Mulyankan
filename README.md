# Mulyankan

**Evidence-grounded preliminary scrutiny for coal research and development proposals.**

[![Repository quality](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/quality.yml)
[![Recovery regression](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/postgres-recovery.yml/badge.svg?branch=main)](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/postgres-recovery.yml)

[Live AWS pilot](https://mulyankan.noip.at/) · [Architecture](docs/ARCHITECTURE.md) · [Evaluation contract](EVALUATION_SYSTEM.md) · [AWS review and benchmark](docs/aws-hackathon/README.md) · [Developer guide](CONTRIBUTING.md) · [Release process](docs/RELEASE_PROCESS.md) · [Engineering roadmap](docs/ROADMAP.md)

Mulyankan combines deterministic eligibility rules, document extraction, criterion-level evidence contracts and advisory machine learning. It keeps institutional decisions with authorized human reviewers. The application is an independent pilot, not an official government evaluation service.

| Evaluation framework | Evidence policy | Cloud reliability |
|---|---|---|
| 23 criteria · 6 categories · 100 marks | Withhold unsupported scores | 12/12 correct synthetic recovery verdicts |

## Current hackathon — Let the Agent Review You (AWS)

**November–December 2026 | Agent-led Well-Architected Review → implemented reliability improvement → measured results.**

This entry builds on the existing Mulyankan application. Earlier HackMatrix materials are preserved as [project history](docs/HISTORICAL_MATERIALS.md), not as evidence of work newly performed for the AWS event.


The AWS Agent Toolkit Well-Architected Review documented 261 practices assessed, not 261 practices passed. For REL09-BP04, an isolated PostgreSQL rehearsal improved correct synthetic recovery verdicts from 6/12 to 12/12 and rejected all nine invalid inputs. These are controlled recovery results, not AI accuracy or a production disaster-recovery guarantee.

- [Official review summary](docs/aws-hackathon/OFFICIAL_REVIEW.md)
- [Benchmark and limitations](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md)
- [Pinned, CI-tested recovery implementation](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/6692ef7c04633c5754b8cbbe3898b9056fb7310a)
- [Submission narrative](docs/aws-hackathon/SUBMISSION_WRITEUP.md)

**Submission status:** technical write-up, review evidence and recovery benchmark are available. The dedicated public video and Builder Center receipt are not confirmed. A source release draft exists; exact AWS deployment parity remains unverified. The proposal workspace requires an approved account.

<div align="center">
  <img src="docs/aws-hackathon/evidence/homepage-desktop.png" width="900" alt="Public AWS pilot homepage captured during the November 30 audit" />
  <br />
  <sub><em>November 30 AWS audit capture; the public landing page was subsequently updated. See the live site for its current appearance.</em></sub>
</div>

## At a glance

| | |
|---|---|
| **Use case** | Preliminary scrutiny of Ministry of Coal Science & Technology research proposals. |
| **Evaluation** | Six categories, 23 criteria and a 100-mark governed rubric. |
| **Evidence policy** | Hard eligibility rules and evidence gates run before advisory ML. |
| **Human authority** | Reviewers, experts and committees retain the institutional decision. |
| **Traceability** | Criterion-level evidence, versioned proposals, review workflow and audit records. |
| **Live AWS pilot** | [mulyankan.noip.at](https://mulyankan.noip.at/) |
| **AWS entry evidence** | [Review, implementation and benchmark](docs/aws-hackathon/README.md) |

> **Decision support only.** Mulyankan is not an autonomous proposal selector. Its bundled model uses brochure-derived weak supervision, not historical institutional decisions. Read [what the model proves and does not prove](#ml-model-what-it-proves-and-what-it-does-not).

> **Public-sector safeguards.** A missing-evidence case can abstain instead of fabricating a total. All expert, conflict-handling and committee actions remain human-owned and auditable.

## Judge quick path

1. [Open the public AWS pilot](https://mulyankan.noip.at/) to understand the application and evidence-grounded workflow.
2. [Read the Agent Toolkit review](docs/aws-hackathon/OFFICIAL_REVIEW.md) and [selected REL09-BP04 finding](docs/aws-hackathon/SELECTED_RECOMMENDATION.md).
3. [Inspect before/after results](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md) and the [raw CSV](docs/aws-hackathon/evidence/recovery-benchmark.csv). The baseline is a reproduced catalog-only comparison, not historical production measurements.
4. [Inspect and rerun the executable regression](scripts/backup/verify-postgres-recovery.sh), or open the [pinned tested source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/45ac4e022d92eca28af2e694a62d29702f0aae9a) and [recovery CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197098).
5. [Read the final technical narrative](docs/aws-hackathon/SUBMISSION_WRITEUP.md) and [submission checklist](docs/aws-hackathon/SUBMISSION_CHECKLIST.md). The dedicated before-and-after video link is still unconfirmed.

| Synthetic recovery metric | Before: catalog-only | After: restore + record digest |
|---|---:|---:|
| Invalid inputs accepted | 6/9 | 0/9 |
| Correct verdicts | 6/12 (50%) | 12/12 (100%) |
| Valid restore verification | Not measured | Median 235 ms |

The results cover two synthetic proposals and 46 criterion outcomes across four cases repeated three times. They do not measure AI accuracy, whole-application recovery time or production RTO/RPO.

## Why this is not a black box

Mulyankan separates three things that are often mixed together in proposal-scoring demos:

- **Hard rules** answer questions such as whether a proposal is eligible to proceed.
- **Evidence contracts** decide whether the document contains enough accepted evidence to score a criterion.
- **Advisory ML** estimates a criterion score only after the evidence gate has been satisfied.

If required evidence is missing, the system can abstain. An abstained evaluation does not pretend that a normal total is available. Human reviewers can disagree with the model at every stage.

See [EVALUATION_SYSTEM.md](EVALUATION_SYSTEM.md) for the full scoring contract.

## Submission package

| Current AWS entry | Evidence |
|---|---|
| Event | [Let the Agent Review You — official page](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you) |
| Entry guide | [AWS hackathon evidence index](docs/aws-hackathon/README.md) |
| Written summary | [Submission write-up](docs/aws-hackathon/SUBMISSION_WRITEUP.md) |
| Architecture | [Observed AWS deployment](docs/aws-hackathon/AWS_ARCHITECTURE.md) |
| Official review | [Agent Toolkit review summary](docs/aws-hackathon/OFFICIAL_REVIEW.md) |
| Improvement | [Selected finding](docs/aws-hackathon/SELECTED_RECOMMENDATION.md) · [Implementation](docs/aws-hackathon/IMPLEMENTATION_DETAILS.md) |
| Benchmark | [Protocol and results](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md) · [Raw CSV](docs/aws-hackathon/evidence/recovery-benchmark.csv) |
| Reproduce | [Recovery script](scripts/backup/verify-postgres-recovery.sh) · [Pinned source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/45ac4e022d92eca28af2e694a62d29702f0aae9a) |
| Verification | [Quality CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197136) · [Recovery CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197098) · [History scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197020) |
| Video | [2:50 recording script](docs/aws-hackathon/VIDEO_SCRIPT.md); public recording not confirmed |
| Readiness | [Limitations](docs/aws-hackathon/FINAL_READINESS_REPORT.md) · [Checklist](docs/aws-hackathon/SUBMISSION_CHECKLIST.md) |

The [engineering documentation index](docs/README.md) covers the product and its development. Prior event reports and presentations are listed separately in [historical materials](docs/HISTORICAL_MATERIALS.md).

## What we built

Mulyankan was built around a simple problem: a proposal score is not very useful if nobody can see **why** it was given. The system reads a proposal, checks scheme and eligibility rules, finds evidence for 23 evaluation criteria, produces an advisory score where evidence is strong enough, and keeps the final decision with human reviewers.

The project is designed around the Ministry of Coal Science & Technology proposal workflow and the practical needs of technical review: traceability, repeatability, abstention when evidence is missing, and a clear audit trail.

A reviewer can use Mulyankan to:

- upload and version proposal documents;
- reject invalid or wrong-scheme submissions before scoring;
- extract text, tables and page-level evidence from PDF/DOCX/TXT files;
- evaluate the active six-category, **23-criterion / 100-mark** rubric;
- open the evidence behind an individual criterion instead of trusting a black-box total;
- leave unsupported criteria unresolved rather than inventing a confident score;
- run technical/financial expert review, conflict handling and adjudication;
- compare model output with blind expert reviews through the Validation Lab and Shadow Review Desk;
- retain audit records for important workflow actions.

## Review workflow in the app

The quickest way to understand the project is to follow the same path a reviewer would use in the app:

1. **Submission Studio** — create a proposal and upload the document package.
2. **Document gate** — check file integrity, scheme compatibility and required proposal content.
3. **Evaluation** — inspect criterion-level evidence, rule results and the advisory score.
4. **Submission History** — revisit proposal versions and previous evaluation state.
5. **Expert review** — record reviewer scores, notes and recommendations.
6. **Validation Lab / Shadow Review Desk** — compare model and expert assessments without allowing the model to make the final institutional decision.

The corresponding implementation lives mainly in `src/features/proposals/`, `src/features/validation/`, `backend/app/services/evaluation_engine.py`, `backend/app/services/evidence_contracts.py`, and `backend/app/services/validation.py`.

### Reproducible sample input

[`data/fixtures/valid-proposal.md`](data/fixtures/valid-proposal.md) is a deliberately synthetic proposal used by the extraction and validation tests. It gives reviewers a small, inspectable input example without publishing private proposal data.

## Earlier product walkthrough

These screenshots illustrate the pre-existing product workflow, not the current AWS hackathon recovery experiment. The [historical walkthrough](https://youtu.be/sQjZfEwkTu4) is retained for context; it is not the required AWS before-and-after video.

### Evidence-backed advisory assessment

When enough supporting evidence is available, Mulyankan shows category-level advisory scores together with suggested improvements, strengths, weaknesses, and risk areas.

![Mulyankan advisory assessment](docs/assets/screenshots/advisory-assessment.png)

### Abstention when evidence is insufficient

The system can withhold an advisory total instead of forcing a score when the proposal does not provide enough evidence for the required criteria.

![Mulyankan evidence-insufficient assessment](docs/assets/screenshots/evidence-insufficient-assessment.png)

## Architecture

```mermaid
flowchart TB
    U[Applicant or reviewer] --> F[React + Vite browser client]
    F --> A[FastAPI]
    A --> P[(PostgreSQL)]
    A --> S[(MinIO or S3 object storage)]
    A --> R[(Redis queue)]
    R --> W[ARQ worker]
    W --> X[Document extraction]
    X --> G[Eligibility rules and evidence contracts]
    G --> M[Advisory ML when evidence is sufficient]
    G --> P
    M --> P
    A --> H[Expert review, validation and committee workflow]
    H --> T[Audit events and version history]
    T --> P
```

More detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Tech stack

- **Frontend:** React 18, TypeScript, Vite, Supabase authentication
- **API:** FastAPI, async SQLAlchemy, Alembic
- **Database:** PostgreSQL
- **Queue:** Redis + ARQ
- **Object storage:** MinIO / S3-compatible storage
- **Document processing:** PDF/DOCX/TXT extraction with OCR fallback
- **ML:** NumPy/scikit-learn criterion classifiers with hash-verified, pickle-free artifacts
- **Deployment:** Docker Compose locally and on AWS EC2, with Caddy and private S3 for the current pilot
- **Checks:** Pytest, Ruff, Mypy, ESLint, TypeScript build, release verification

## Run locally

### Prerequisites

- Docker Desktop or Docker Engine with Docker Compose
- Git
- A Supabase project for frontend sign-in (email/password auth), with its project URL and publishable/anon key

### Start the full stack

```bash
git clone https://github.com/himanshu051116/Algonauts-Mulyankan.git
cd Algonauts-Mulyankan
cp .env.example .env
```

Fill the required values in `.env`. At minimum, configure the database/storage secrets plus `VITE_SUPABASE_URL`, `VITE_SUPABASE_PUBLISHABLE_KEY`, and `SUPABASE_URL`. Then run:

```bash
docker compose up --build -d
```

The migration container applies Alembic migrations and seeds the active scheme/rubric/model registry automatically. To give the first confirmed Supabase user administrator access, run the bootstrap command with that user's Supabase UUID and email:

```bash
docker compose exec \
  -e BOOTSTRAP_ADMIN_UID=<supabase-user-uuid> \
  -e BOOTSTRAP_ADMIN_EMAIL=<administrator-email> \
  backend python -m scripts.bootstrap_admin
```

Open:

- Frontend: `http://localhost:3000`
- API: `http://localhost:8000`
- Liveness: `http://localhost:8000/health`
- Readiness: `http://localhost:8000/health/ready`

Windows-specific notes are in [docs/LOCAL_WINDOWS_RUNTIME.md](docs/LOCAL_WINDOWS_RUNTIME.md).

### Frontend development

```bash
npm ci
npm run dev
```

### Backend development

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r backend/requirements-dev.txt
PYTHONPATH=backend pytest -q
```

In Windows PowerShell, use:

```powershell
$env:PYTHONPATH = "backend"
pytest -q
```

## Repository map

```text
.
├── backend/
│   ├── app/
│   │   ├── routers/         API endpoints
│   │   ├── services/        Evaluation, evidence, review, storage and governance
│   │   ├── ml/              Training, inference and model gates
│   │   └── models/          Database models
│   └── tests/               Regression, workflow and security tests
├── src/                     React/TypeScript application
├── data/                    Rubrics, rules, evidence contracts, model artifacts
├── migrations/              Alembic schema history
├── scripts/                 Quality, release, backup and operations scripts
├── docs/                    Architecture, validation, deployment and build notes
├── .github/workflows/       CI checks
└── docker-compose.yml       Local full-stack environment
```

For a code-oriented tour of the important files, see [docs/CODE_WALKTHROUGH.md](docs/CODE_WALKTHROUGH.md).

## Project governance

- [Contributing and development workflow](CONTRIBUTING.md)
- [Security and responsible disclosure](SECURITY.md)
- [Documentation index](docs/README.md)
- [Release and operations guide](docs/PRODUCTION_DEPLOYMENT.md)

No repository license has been declared. Contact the project owner for reuse permissions.

## ML model: what it proves and what it does not

The active policy is `moc-brochure-hybrid-ml-v2-evidence-v1`. The packaged model uses criterion-specific word/character features and logistic SGD classifiers stored as compressed NumPy arrays and loaded with `allow_pickle=False`.

The bootstrap training examples are **brochure-derived weak supervision**, not historical expert-labelled institutional decisions. The generated bootstrap JSONL is deliberately not tracked in Git; it can be recreated from the versioned weak-label specification. Bootstrap holdout metrics therefore measure recovery of generated labels, not agreement with real MoC/CMPDI decisions.

A real institutional deployment would still require expert-adjudicated proposal data, leakage-safe external evaluation, calibration, error analysis and approval through the validation workflow.

Key files:

- [data/training/moc-brochure-weak-label-spec-v1.yaml](data/training/moc-brochure-weak-label-spec-v1.yaml)
- [data/training/expert-labelled-record.schema.json](data/training/expert-labelled-record.schema.json)
- [data/models/moc-brochure-hybrid-ml-v2/model_card.json](data/models/moc-brochure-hybrid-ml-v2/model_card.json)
- [docs/MULYANKAN_0.8_EXPERT_VALIDATION_SHADOW_PILOT.md](docs/MULYANKAN_0.8_EXPERT_VALIDATION_SHADOW_PILOT.md)

Regenerate the bootstrap data and model:

```bash
PYTHONPATH=backend python -m app.ml.training --regenerate-bootstrap
```

Train from expert-adjudicated JSONL records:

```bash
PYTHONPATH=backend python -m app.ml.training \
  --expert-dataset /secure/path/expert-labelled-proposals.jsonl
```

## Security choices that matter here

The security work is tied to the proposal-review workflow rather than added as a generic checklist:

- proposal versions are immutable once used for evaluation;
- authorization is checked around proposal, evaluation and review access;
- uploaded files are stored privately and served with short-lived signed links;
- malware scanning can fail closed;
- controlled exports use HMAC-SHA256 integrity envelopes;
- model artifacts are hash-verified and do not rely on pickle loading;
- release packaging scans for common secret patterns and excludes local/runtime files.

Never commit `.env`, service-role keys, database passwords, signing keys, deployment tokens or private proposal datasets.

## Checks

The repository includes CI and local checks for backend tests, lint/type checking, frontend buildability, Compose configuration and controlled source packaging.

```bash
python -m compileall -q backend/app backend/scripts scripts/quality
python scripts/quality/validate_docs.py
ruff check backend/app backend/scripts backend/tests migrations/versions migrations/env.py scripts/quality
mypy backend/app
PYTHONPATH=backend pytest -q
npm run lint
npm run build
python scripts/quality/validate_compose.py
```

Controlled release check:

```bash
python scripts/quality/create-release.py --output-dir release
python scripts/quality/verify-release.py --release-dir release
```

CI configuration: [.github/workflows/quality.yml](.github/workflows/quality.yml).

## Project notes

If you want to go deeper after reading the code:

- [Architecture](docs/ARCHITECTURE.md)
- [Code walkthrough](docs/CODE_WALKTHROUGH.md)
- [Evaluation contract](EVALUATION_SYSTEM.md)
- [Phased development report](docs/PHASED_DEVELOPMENT_REPORT.md)
- [Release changelog](CHANGELOG_MULYANKAN_REBUILD.md)
- [0.8.0 verification report](docs/VERIFICATION_REPORT_0.8.0.md)
- [Historical project reports and presentations](docs/HISTORICAL_MATERIALS.md)

## Team Algonauts

Mulyankan is developed by **Team Algonauts**. The current AWS hackathon entry builds on the pre-existing research-scrutiny application. The new contribution is the documented agent-led review and reproducible recovery verification; the earlier application development and HackMatrix artifacts retain their original provenance.

## Application source version

**0.8.0** — the version of the application in this repository, distinct from the AWS public landing-page revision.

The public GitHub repository was initialized from the team's working source snapshot during final submission preparation on 9 August 2026. Earlier implementation changes are documented in the migrations, changelog and phased development notes; the Git commit log is used only for activity that actually occurred after repository initialization.
