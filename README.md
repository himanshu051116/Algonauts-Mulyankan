# Mulyankan

**AI-assisted research proposal scrutiny, with evidence behind every assessment.**

Built by Team Algonauts · AWS-hosted pilot · Application version 0.8.0

[![Repository quality](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/quality.yml)
[![Recovery regression](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/postgres-recovery.yml/badge.svg?branch=main)](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/postgres-recovery.yml)
[![Credential history scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/credential-history.yml/badge.svg?branch=main)](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/workflows/credential-history.yml)

[Watch our three-minute AWS hackathon demo](https://youtu.be/FuXHGdqV3_o) · [Live application](https://mulyankan.noip.at/) · [Public workspace](https://mulyankan.noip.at/workspace) · [Reviewer guide](https://mulyankan.noip.at/review.html) · [Plain-text index](https://mulyankan.noip.at/llms.txt) · [AWS hackathon entry](docs/aws-hackathon/README.md) · [Architecture](docs/aws-hackathon/AWS_ARCHITECTURE.md) · [Documentation](docs/README.md)

![Mulyankan AWS hackathon — evaluation workflow, REL09-BP04, scaled synthetic recovery benchmark and reported AWS recovery rehearsal](docs/aws-hackathon/evidence/Mulyankan_Infographic_QR_Fixed.png)

*Architecture and measured recovery results from the November 30 audit. The graphic is a technical illustration, not a live screenshot. [Review summary](docs/aws-hackathon/OFFICIAL_REVIEW.md) · [Benchmark](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md).*

## Public read-only workspace (source preview)

Open `/workspace` (or `/demo`) to explore the actual Mulyankan dashboard, submission form, history interface and blank evaluation report without signing in. The same production UI components are used; data and scores are not loaded. Uploads, evaluation, private records, decisions and administrative actions require authentication. No guest account or production API requests are needed. This post-submission frontend enhancement has not been verified on the live AWS pilot. Run locally with `npm run dev` and open `/workspace`. See [public workspace notes](docs/PUBLIC_DEMO.md).

## Why I built Mulyankan

A research proposal can take a lot of time to review, especially when its documents, scheme requirements, technical claims and financial details have to be examined separately. I wanted to build something that helps reviewers understand not just the score, but the reason and evidence behind it.

Our team developed Mulyankan around the coal research and development proposal workflow. It checks eligibility, extracts document evidence, applies a structured evaluation framework and helps experts review the findings. When the evidence is insufficient, it can withhold a score instead of inventing one. Final decisions remain with authorised human reviewers.

| Evaluation criteria | Categories | Rubric |
|---:|---:|---:|
| 23 | 6 | 100 points |

## AWS hackathon — Let the Agent Review You

For this event, I wanted to look beyond the application itself and examine whether its cloud architecture could recover reliably when something went wrong. We used Codex with the AWS-owned Agent Toolkit Well-Architected Review skill. The documented assessment covered 261 practices across the six workload pillars and Cloud Foundations.

The review identified **REL09-BP04 — periodic recovery to verify backup integrity**. Our pilot did not have a verified restore routine. A readable backup catalogue alone cannot tell us whether we will recover the right application records.

We implemented an isolated PostgreSQL restore test that checks recovered data against an expected SHA-256 digest, and added repeatable verification to GitHub Actions.

### What changed

| Synthetic recovery metric | Before: catalogue only | After: restore and verify |
|---|---:|---:|
| Correct verdicts | 6/12 | 12/12 |
| Invalid inputs incorrectly accepted | 6/9 | 0/9 |
| Valid archive verification | Not measured | Median 235 ms |

The AWS test used two synthetic proposals and 46 criterion outcomes, with four cases repeated three times. The later CI run independently reproduced the same correctness results. The baseline was a reproduced comparison, not a historical production backup process. We treat the finding as **partially remediated**: independent workload backups and full production recovery still need verification.

[Official review summary](docs/aws-hackathon/OFFICIAL_REVIEW.md) · [Selected finding](docs/aws-hackathon/SELECTED_RECOMMENDATION.md) · [AWS benchmark and raw results](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md) · [Actual CI reproduction](docs/aws-hackathon/evidence/CI_RECOVERY_REPRODUCTION.md)

### Submission links

| Evidence | Link |
|---|---|
| Official event | [AWS Builder Center](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you) |
| Written entry | [Our submission write-up](docs/aws-hackathon/SUBMISSION_WRITEUP.md) |
| AWS workload | [Architecture and deployment](docs/aws-hackathon/AWS_ARCHITECTURE.md) |
| Implementation | [Recovery script](scripts/backup/verify-postgres-recovery.sh) |
| Tested code | [Pinned source revision](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/89bc68310ddc3fd77bc8cc9733ef1c36973c8f8e) |
| Verified source checks | [Quality CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46548051139) · [Recovery CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46548051063) · [History scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46548051147) |
| Demo | [Primary hackathon video (three-minute format)](https://youtu.be/FuXHGdqV3_o) · [Extended technical walkthrough (supplementary; longer than three minutes)](https://youtu.be/qs7p3W44f84) · [Recording script](docs/aws-hackathon/VIDEO_SCRIPT.md) |
| Submission readiness | [Final verification record](docs/aws-hackathon/FINAL_VERIFICATION.md) |

The application predates this event. The new AWS contribution is the agent-led review, recovery validation implementation and measured results. [Earlier HackMatrix materials](docs/HISTORICAL_MATERIALS.md) remain available as project history, not evidence of new work during this event.

## How Mulyankan works

```mermaid
flowchart LR
  A["Proposal documents"] --> B["Document and eligibility checks"]
  B --> C["Evidence mapping"]
  C --> D["Advisory evaluation or abstention"]
  D --> E["Expert review and governance"]
  E --> F["Versioned records and audit trail"]
```

The application includes proposal submission and versioning, PDF/DOCX/TXT extraction with OCR fallback, evidence-linked assessment, expert and committee review, and a validation workflow for comparing advisory model outputs with expert assessments.

The model uses brochure-derived weak supervision, not historical institutional decisions. Its bootstrap metrics do not establish agreement with real expert assessments. Our [evaluation contract](EVALUATION_SYSTEM.md) and [expert validation plan](docs/ML_VALIDATION_PLAN.md) explain the distinction.

[Sample synthetic proposal](data/fixtures/valid-proposal.md) · [Application architecture](docs/ARCHITECTURE.md) · [Code walkthrough](docs/CODE_WALKTHROUGH.md) · [Earlier application screenshots](docs/HISTORICAL_MATERIALS.md)

## Architecture and technology

| Layer | Implementation |
|---|---|
| Frontend | React, TypeScript, Vite |
| Authentication | Supabase Auth |
| Backend | FastAPI, async SQLAlchemy, Alembic |
| Database | PostgreSQL |
| Background jobs | Redis and ARQ |
| Document storage | Private AWS S3; MinIO for local development |
| ML and extraction | NumPy, scikit-learn, PDF/DOCX extraction, OCR |
| AWS deployment | EC2, encrypted EBS, Caddy HTTPS, Systems Manager, IAM instance role |
| Automation | GitHub Actions, Pytest, Ruff, Mypy, ESLint, Chromium smoke tests, release verification |

The current AWS pilot is a single-host, single-AZ deployment in Sydney. It is deliberately modest in scope; it is not a high-availability production architecture. The [AWS architecture document](docs/aws-hackathon/AWS_ARCHITECTURE.md) includes the observed infrastructure, costs and limitations.

## Reproduce the recovery improvement

With Docker running, clone the repository and run:

```bash
git clone https://github.com/himanshu051116/Algonauts-Mulyankan.git
cd Algonauts-Mulyankan
docker pull postgres:16-alpine
bash scripts/backup/verify-postgres-recovery.sh
```

The script creates its own temporary network-isolated PostgreSQL container and synthetic records. It does not use production credentials, mounts or proposal data. Its four scenarios are valid, wrong-content, truncated and missing archives. See the [benchmark protocol](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md) for the original AWS results and scope. The recovery workflow also validates its emitted rows and retains a CSV and JSON result artifact; see [recovery evidence](docs/aws-hackathon/evidence/README.md).

## Run the application locally

Requirements: Git, Docker with Compose, and a Supabase project with email/password authentication enabled.

```bash
git clone https://github.com/himanshu051116/Algonauts-Mulyankan.git
cd Algonauts-Mulyankan
cp .env.example .env
```

Configure the database and storage secrets and Supabase settings in the local environment file, including `VITE_SUPABASE_URL`, `VITE_SUPABASE_PUBLISHABLE_KEY` and `SUPABASE_URL`. Never commit the populated environment file. Because the local PostgreSQL password is interpolated into a database URL, use a long URL-safe random password. Configure Supabase Auth redirect URLs for `/auth/callback` and `/auth/reset-password`. Then start the stack:

```bash
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

See the [contributor guide](CONTRIBUTING.md) and [Windows instructions](docs/LOCAL_WINDOWS_RUNTIME.md) for setup details.

The frontend runs at http://localhost:3000 and the API at http://localhost:8000. Once a confirmed Supabase account exists, an authorised operator can bootstrap the initial administrator using the documented command:

```bash
docker compose exec \
  -e BOOTSTRAP_ADMIN_UID=<supabase-user-uuid> \
  -e BOOTSTRAP_ADMIN_EMAIL=<administrator-email> \
  backend python -m scripts.bootstrap_admin
```

## Repository guide

| Location | Purpose |
|---|---|
| [src/](src/) | React application and API clients |
| [backend/](backend/) | API, evaluation, services and regression tests |
| [data/](data/) | Rubrics, model artifacts and synthetic fixtures |
| [migrations/](migrations/) | Database schema history |
| [scripts/](scripts/) | Recovery, release and operations tooling |
| [docs/](docs/) | Architecture, validation, deployment and engineering notes |
| [docs/aws-hackathon/](docs/aws-hackathon/) | Current AWS entry and evidence |

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Release process](docs/RELEASE_PROCESS.md) · [Roadmap](docs/ROADMAP.md)

## Current limitations

The review and recovery tests demonstrate a real improvement within their synthetic scope. We have not yet established full production recovery, exact live-to-repository source parity, or institutional validation of the model. The original V8.1 installer matches the archived AWS release object byte-for-byte, but the entire running application is not thereby verified. Authenticated live upload and reviewer isolation need further testing. The v0.8.0 source release draft and official entry receipt are not confirmed as published or accepted.

## About the project

I'm Himanshu Shukla, and Mulyankan is a project developed with **Team Algonauts**. I want to make research proposal evaluation more structured, transparent and useful to the people making the final decisions.

Mulyankan is an independent research technology pilot, not an official government evaluation service or an autonomous funding decision-maker. No reuse licence has been declared; contact the project owner regarding permissions.
