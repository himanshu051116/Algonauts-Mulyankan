# Scaled PostgreSQL recovery drills

This is follow-up work dated December 1, 2026, after Mulyankan's Builder Center entry was published. The original hackathon experiment, write-up, and video retain their original scope. [Published entry](https://builder.aws.com/project/3MqbrNyMzOWg5sMKtLDVKw8m3qb/mulyankan-evidence-grounded-ai-evaluation-with-verified-aws-recovery) · [Original AWS benchmark](aws-hackathon/BEFORE_AFTER_BENCHMARK.md)

## What the drill tests

| Dataset | Synthetic proposals | Criterion outcomes |
| --- | ---: | ---: |
| Small | 100 | 2,300 |
| Medium | 1,000 | 23,000 |
| Large | 10,000 | 230,000 |

Each dataset has a valid custom-format archive, a restorable archive with one changed outcome evidence excerpt and the same row counts, a truncated archive, and a missing path. Each case runs three times. Each existing archive gets a catalogue-only verdict and is then tested against a freshly created target database. Verification checks row counts and SHA-256 over the deterministically ordered table contents. A failed fixture verdict fails the workflow.

Fixtures contain deterministic, distinct evidence text, two indexed tables, and a foreign key. Each dataset gets its own PostgreSQL 16 container with a private network namespace, no network access, published ports, application credentials, or persistent database storage. Trials within one dataset share the container and can benefit from warm caches. The database uses tmpfs. These timings describe the controlled database restore and verification steps. They exclude retrieving an archive from S3, provisioning a replacement host, starting application services, and resuming proposal traffic.

## Measured results

The December 1 full run used a GitHub-hosted Ubuntu 24.04 runner and PostgreSQL 16.16. All nine valid archives were accepted and all 27 invalid inputs were rejected. The catalogue-only check accepted 18 of those bad inputs. A row-count check would also have accepted the nine restorable wrong-content inputs. SHA-256 caught the change in each of them.

| Proposals | Criterion outcomes | Restore median | Verify median | Combined median (range) | Container CPU median | Peak container memory | Valid archive |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | 2,300 | 56.4 ms | 84.5 ms | 140.9 ms (140.8–147.5) | 113.3 ms | 100.0 MiB | 0.20 MiB |
| 1,000 | 23,000 | 86.1 ms | 110.8 ms | 197.1 ms (194.0–200.4) | 195.2 ms | 114.0 MiB | 2.01 MiB |
| 10,000 | 230,000 | 589.2 ms | 396.2 ms | 993.2 ms (985.4–1,019.4) | 1,021.2 ms | 258.8 MiB | 20.05 MiB |

Timings summarize the three valid restores at each size. The combined median is calculated per trial. The large-case range crosses one second, so this run does not establish a sub-second threshold. The CI measurements and the original two-proposal AWS measurements use different fixtures and environments.

[GitHub Actions run](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46579948751) · [All 36 trial rows](evidence/recovery-scale-20261201/trials.csv) · [Summary and environment metadata](evidence/recovery-scale-20261201/summary.json)

## Schedule and evidence

| Trigger | Profile | Expected trials |
| --- | --- | ---: |
| Wednesday at 04:19 UTC | Medium | 12 |
| First day of the month at 04:43 UTC | Small, medium, and large | 36 |
| Manual workflow dispatch | Choose either profile | 12 or 36 |
| Pull request affecting the benchmark or workflow | Small, medium, and large | 36 |

GitHub runs schedules from the default branch. The separate two-proposal smoke test continues to use its original workflow. [Scaled workflow](../.github/workflows/postgres-recovery-scale.yml) · [GitHub schedule behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

- `trials.csv` records the expected verdict, catalogue and restore results, archive size, restored counts and digest, restore wall time, validation wall time, combined time, and container CPU time where available.
- `summary.json` records valid-trial minima, medians, and maxima, fixture size, PostgreSQL database size, archive size, runner provenance, and the PostgreSQL image ID and repository digest. Peak container memory is measured over the whole dataset run, including fixture preparation. CPU excludes the runner-side SHA-256 computation. Missing container counters are recorded as unavailable.
- `run.log` preserves the runner output. GitHub retains the artifacts for up to 90 days. An unexpected result fails the check and preserves evidence produced before the failure.

## Reproduce

From the repository root on a Linux Docker host with Python 3:

```bash
docker pull postgres:16-alpine
python3 scripts/backup/benchmark-postgres-recovery.py --profile full --output /tmp/mulyankan-recovery-scale
```

Use the recorded repository digest with `--image` after pulling that digest to repeat a specific run. Record the runner type and compare equivalent profiles, image, and execution conditions. With three successful restores per dataset, report the range and median.

## Targeted reassessment

The scaled tests strengthen the validation and repeatability evidence for **REL09-BP04**. The workload finding remains **partially remediated**. The drill uses generated fixtures and a fresh CI container. At the time of this benchmark, protected production backups and replacement-host recovery remained open. A subsequent December 1 follow-up records independently inspected protected S3 configuration and team-reported replacement-host recovery results in [AWS recovery drill](AWS_RECOVERY_DRILL_20261201.md). Primary drill logs are still pending public inspection; representative populated-workload recovery and formal recovery objectives remain open. [AWS REL09-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)
