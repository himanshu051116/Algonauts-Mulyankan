# Mulyankan — From evidence-grounded research scrutiny to verified cloud recovery

**Team Algonauts | AWS Let the Agent Review You**

## What we built and why

I started working on Mulyankan because research proposal evaluation involves much more than assigning a score. Reviewers have to inspect different documents, eligibility conditions, technical details and financial claims. A score is useful only when its reasoning and supporting evidence can be understood.

Our team built an AI-assisted preliminary scrutiny platform for coal R&D proposals. Mulyankan checks eligibility, extracts document evidence and applies a 23-criterion, six-category, 100-point framework. It can withhold unsupported scores, and final decisions remain with authorised reviewers. The model uses brochure-derived weak supervision; agreement with actual institutional decisions has not been established.

## What I focused on for the AWS hackathon

Mulyankan already existed before this event. For this hackathon, I wanted to use an agent to review the cloud architecture and identify a specific weakness we could address and measure.

The pilot runs on EC2 in Sydney with Caddy HTTPS, React, FastAPI, PostgreSQL, Redis and an ARQ worker. Private S3 stores proposal documents, Supabase provides identity and Systems Manager supports administration. PostgreSQL holds proposal versions, criterion outcomes and review records, which makes the integrity of recovered records important.

[Live pilot](https://mulyankan.noip.at/) · [Observed AWS architecture](AWS_ARCHITECTURE.md) · [Previous project materials](../HISTORICAL_MATERIALS.md)

## What the agent found

We used Codex with the AWS-owned Agent Toolkit Well-Architected Review skill, version 5 at revision `a2ba262c1a05b69c0bc3c77ccd86b10f083079d0`. The documented review assessed 261 practices across six workload pillars and Cloud Foundations. Ten sampled source citations matched the official documentation. Assessment coverage does not mean that every practice was satisfied; the public summary is not the original review ledger.

One finding stood out: **REL09-BP04 — perform periodic recovery to verify backup integrity**. The pilot did not have a verified restore routine. A backup catalogue might be readable even when the archive cannot restore the correct records.

[Review summary](OFFICIAL_REVIEW.md) · [Selected finding](SELECTED_RECOMMENDATION.md)

## What we implemented

We added a PostgreSQL recovery rehearsal that restores synthetic records into an empty database, queries them in a stable order and compares the recovered data with an expected SHA-256 digest. The temporary container has no production credentials, data mounts or network access. We also added a repeatable GitHub Actions workflow.

[Implementation](IMPLEMENTATION_DETAILS.md) · [Recovery script](../../scripts/backup/verify-postgres-recovery.sh) · [CI workflow](../../.github/workflows/postgres-recovery.yml)

## Before and after

On November 30, 2026, the AWS rehearsal used the same PostgreSQL 16 image as the workload. We evaluated four cases — valid, wrong-content, truncated and missing — three times each, with two synthetic proposals and 46 criterion outcomes.

| Metric | Catalogue-only baseline | Restore and record-digest verification |
|---|---:|---:|
| Invalid inputs accepted | 6/9 | 0/9 |
| Correct verdicts | 6/12 (50%) | 12/12 (100%) |
| Valid restore verification duration | Not applicable | Median 235 ms (197–259 ms) |

The comparison baseline was `pg_restore --list`, not an actual historical production recovery process. The new check improved correct verdicts by 50 percentage points in the tested cases. A separate CI run reproduced the same correctness result. Its timing is not directly comparable to the AWS experiment.

[Benchmark protocol](BEFORE_AFTER_BENCHMARK.md) · [Original AWS CSV](evidence/recovery-benchmark.csv) · [Actual CI reproduction](evidence/CI_RECOVERY_REPRODUCTION.md)

## What is verified, and what remains

The original AWS audit checked HTTPS, readiness and rejection of unauthenticated requests. The reviewed local source passed 305 Python tests (3 skipped) and 12 frontend tests. Later repository quality, synthetic recovery and credential history checks passed on the pinned source snapshot below. Browser smoke tests use synthetic service responses.

The finding is **partially remediated**. We demonstrated recovery verification for controlled fixtures, not complete production disaster recovery. Independent protected backups, recovery objectives, workload-scale restore testing and authorised live role-isolation tests remain necessary. The V8.1 installer archive matches the AWS release object, but exact currently running application source parity is not established. The measured 235 ms is not a production RTO.

## References

- [AWS hackathon evidence index](README.md)
- [Pinned tested source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/0442cbca216a693dcfc7683f04e00cdd296b9485) · [Original tested recovery implementation](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/6692ef7c04633c5754b8cbbe3898b9056fb7310a)
- [Repository quality](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46546563883) · [Recovery regression](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46546563913) · [Credential history scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46546564166)
- [Final verification and outstanding items](FINAL_VERIFICATION.md)

The verified v0.8.0 source release remains a draft at an earlier commit. Our [primary three-minute-format before-and-after demonstration](https://youtu.be/FuXHGdqV3_o) is the intended submission video; independent signed-out playback and duration verification remain pending. The [Extended technical walkthrough (supplementary; longer than three minutes)](https://youtu.be/qs7p3W44f84) is provided only for additional technical context. The Builder Center submission receipt is not confirmed. Mulyankan is an independent pilot and does not claim government endorsement.
