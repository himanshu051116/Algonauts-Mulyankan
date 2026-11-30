# Mulyankan — From evidence-grounded research scrutiny to verified cloud recovery

## Problem and solution

Mulyankan is an independent AWS-hosted pilot for preliminary scrutiny of coal R&D proposals. Applicants submit a document package; hard eligibility rules and evidence contracts precede advisory ML. Reviewers inspect supporting passages and unresolved criteria across a 23-criterion, six-category, 100-point framework. Humans retain final decision authority. The packaged model is weakly supervised from brochure-derived examples; agreement with real institutional decisions has not been established.

## Current-event contribution

The research-scrutiny product predates this event. This submission concerns the AWS-hosted workload, the agent-led Well-Architected Review, the selected REL09-BP04 improvement and the measured recovery regression. [Earlier project materials](../HISTORICAL_MATERIALS.md) are historical context only.

## Architecture

The pilot runs on EC2 in Sydney with Caddy HTTPS, a React frontend, FastAPI, PostgreSQL, Redis and an ARQ evaluation worker. Private S3 stores proposal files; Supabase provides identity and Systems Manager supports administration. PostgreSQL contains application state, proposal versions, criterion outcomes and review records. [Architecture and provenance](AWS_ARCHITECTURE.md) · [Public pilot](https://mulyankan.noip.at/).

## Agent-led review

Codex used the AWS-owned Agent Toolkit Well-Architected Review skill, version 5 at revision `a2ba262c1a05b69c0bc3c77ccd86b10f083079d0`. The documented review assessed 261 practices across six workload pillars and Cloud Foundations. Coverage does not mean that every practice was satisfied. Ten sampled source citations matched the official documentation; the original ledger is retained separately from the public summary. See [review summary](OFFICIAL_REVIEW.md).

## Selected recommendation and implementation

The review identified REL09-BP04 (periodic recovery to verify backup integrity) as a Reliability gap: the pilot lacked a verified restore routine. A readable archive catalog alone cannot establish correct recovered application records. We implemented an isolated PostgreSQL recovery rehearsal and a repeatable CI regression workflow. The test restores into an empty database and compares a SHA-256 digest of ordered synthetic records, without production credentials, data mounts or network access.

- [Selected recommendation](SELECTED_RECOMMENDATION.md)
- [Implementation and acceptance criteria](IMPLEMENTATION_DETAILS.md)
- [Executable test](../../scripts/backup/verify-postgres-recovery.sh)
- [CI workflow](../../.github/workflows/postgres-recovery.yml)

## Measured before and after

On November 30, 2026, the same PostgreSQL 16 image as the workload was used for isolated AWS synthetic trials. Four input cases (valid, wrong-content, truncated and missing) were repeated three times. The reproduced comparison baseline was `pg_restore --list`, not a historical production recovery process.

| Metric | Catalog-only baseline | Restore and record-digest verification |
|---|---:|---:|
| Invalid inputs incorrectly accepted | 6/9 | 0/9 |
| Correct verdicts | 6/12 (50%) | 12/12 (100%) |
| Valid-input restore verification duration | Not applicable | Median 235 ms (197–259 ms) |

The successful fixture contained two synthetic proposals and 46 criterion outcomes. Verification improved correct verdicts by 50 percentage points. The time measures the isolated restore-and-digest step, excluding whole-application recovery. This is not AI accuracy, a measured production RTO/RPO or proof of independent production backups.

[Benchmark protocol](BEFORE_AFTER_BENCHMARK.md) · [Raw AWS results](evidence/recovery-benchmark.csv) · [Independent CI reproduction](evidence/CI_RECOVERY_REPRODUCTION.md).

The later CI run reproduced the same 6/12 to 12/12 correctness result on its own runner. The post-change finding is classified as **partially remediated** based on the available evidence, not a new official agent review or a full production recovery claim.

## Verification and limitations

The audit verified public HTTPS, readiness and unauthenticated request rejection. The reviewed local source passed 305 Python tests (3 skipped) and 12 frontend tests. Full authenticated upload/evaluation and role-isolation checks remain incomplete. The recovery workflow is now on the default branch with push, pull-request and scheduled triggers. Later repository quality, recovery and credential history workflows passed on the pinned main snapshot. Browser smoke tests use synthetic service responses and are not proof of live applicant/reviewer authorization. Independent protected backups, recovery objectives and an authorised production recovery rehearsal remain future work.

The V8.1 public frontend was built separately on AWS; exact deployed source parity with this repository and later landing edits are not verified. The public website is a demonstration, not a claim of government endorsement.

## Submission references

- [Hackathon evidence index](README.md)
- [Pinned current repository source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/45ac4e022d92eca28af2e694a62d29702f0aae9a)
- [Original CI-tested recovery implementation](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/6692ef7c04633c5754b8cbbe3898b9056fb7310a)
- [Repository quality](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197136) · [Recovery regression](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197098) · [Credential history scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197020)
- A verified v0.8.0 source release draft was created at an earlier commit; public publication and deployed source parity are unconfirmed.
- [Readiness and limitations](FINAL_READINESS_REPORT.md)
- Dedicated before-and-after video: pending confirmed public link.
- Builder Center receipt: not confirmed.

This is the completed technical narrative for the entry, not confirmation that the event submission has been accepted.
