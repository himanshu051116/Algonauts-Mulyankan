# Mulyankan recovery evidence

**The clean-host drill was run after the competition submission cutoff on December 1, 2026.** The November 30 synthetic experiment is the original submission evidence. [Published project](https://builder.aws.com/project/3MqbrNyMzOWg5sMKtLDVKw8m3qb/mulyankan-evidence-grounded-ai-evaluation-with-verified-aws-recovery) · [Official Rules](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you?tab=rules)

![Post-competition PostgreSQL recovery infographic showing the measured backup age, verified database recovery time, application smoke-test time and test limits](aws-recovery-drill.svg)

## Original REL09-BP04 finding

The November 30 ledger recorded **Not Implemented · High risk** at `S01.md:43`. The evidence identified a manual PostgreSQL dump script and found no scheduled restoration or post-restore invariant check. The ledger gave this recommendation.

> Add an isolated, periodically runnable PostgreSQL restore experiment with row-level validation and measured duration. Demonstrate first with synthetic data, then link it to separately approved backups.

[Recovered original ledger](wa-review-20261130/README.md) · [AWS REL09-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)

## Reliability reassessments

| When | Evidence | REL09-BP04 result |
| --- | --- | --- |
| November 30, original experiment | Two synthetic proposals and 46 criterion outcomes. Correct verdicts rose from 6/12 with catalog-only inspection to 12/12 using an isolated restore and content checks. | Partial remediation in the pilot. [Original benchmark](../BEFORE_AFTER_BENCHMARK.md) |
| December 1, scaled CI | All 36 verdicts matched across 100, 1,000 and 10,000 synthetic proposals. Separate scheduled synthetic checks were enabled. | Broader validation and repeatability, with synthetic fixtures. [Scaled results and reproducibility](../../RECOVERY_DRILLS.md) |
| December 1, clean-host AWS rehearsal | A version-locked backup of the AWS pilot database was restored and checked using a fresh host and the deployed backend image. | Partial implementation at workload level. Routine testing of live backups, representative proposal data and application failover remain open. [Targeted reassessment below](#targeted-aws-reassessment) |

## What the clean-host drill proved

The pilot's daily logical PostgreSQL backup writes to a separate S3 bucket with encryption, versioning and 30-day Object Lock governance retention. The writer received HTTP 403 on a test read. A separate read role retrieved the exact version on a fresh, encrypted EC2 instance in a different VPC and Availability Zone, with no inbound rules. The pilot and recovery resources shared the Sydney AWS Region and account.

The 121,272-byte archive matched its SHA-256 checks. PostgreSQL restored in a single transaction and the schema revision and four row counts matched the source. This snapshot contained zero proposals and two user rows. The restored API and worker ran from the exact deployed backend image with isolated substitutes for surrounding services. Liveness passed, eight readiness checks passed, and the anonymous proposal-list request returned HTTP 401. The live homepage, liveness and readiness endpoints returned HTTP 200 after the drill. The temporary host, its encrypted root volume and its security group were removed.

| Milestone | UTC on December 1, 2026 |
| --- | --- |
| Recovery point captured | 05:30:25.930 |
| Simulated incident began | 05:37:29.362 |
| First attempt stopped before import because the scoped reader could not see retention metadata | 05:40:42.483 |
| Second attempt stopped before import because an isolated storage image was unavailable | 05:44:27.020 |
| Database contents verified against baseline | 05:46:43.912 |
| Application smoke checks passed | 05:47:35.165 |

| Observed measure | Result |
| --- | ---: |
| Backup age at simulated incident | **7 min 3.4 sec** |
| Incident to verified database recovery | **9 min 14.6 sec** |
| Incident to passing application checks, including both retries | **10 min 5.8 sec** |
| PostgreSQL import alone, successful attempt | 0.65 sec |

[Machine-readable drill observations](aws-recovery-drill-20261201.json)

The backup used for the drill was created manually shortly before the simulated incident. Routine backup age depends on the most recent successful daily run. These measurements cover the database and backend rehearsal. Uploaded proposals, production sign-in, frontend recovery, public failover and production load still require validation. Business-approved recovery point and time objectives were unavailable.

## Targeted AWS reassessment

Ten practices were reassessed in the backup and disaster recovery areas. The clean-host result advanced the PostgreSQL evidence, with residual same-account exposure and broader workload dependencies.

| Practice | November 30 | December 1 |
| --- | --- | --- |
| [REL09-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp01.html) Identify and back up required data | Partially implemented | Partially implemented. The database and backend image were protected. Document and configuration recovery remain open. |
| [REL09-BP02](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp02.html) Secure and encrypt backups | Partially implemented | Partially implemented. Encrypted copies and split writer and reader roles were verified. Wider access auditing remains open. |
| [REL09-BP03](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp03.html) Automate backups | Not implemented | Partially implemented. The daily timer was active and the first manual run passed. Scheduled success and missed-backup alerting remain unverified. |
| [REL09-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html) Test logical restores | Not implemented | Partially implemented. The clean-host drill passed. Live-backup drills still need repetition and broader coverage. |
| [REL09-BP05](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp05.html) Protect backup copies | Not implemented | Partially implemented. Governance retention was verified. Account or Region loss and privileged bypass remain outside the protection demonstrated. |
| [REL13-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html) Define recovery objectives | Cannot determine | Cannot determine. The observed measures have no approved business targets for comparison. |
| [REL13-BP02](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp02.html) Define recovery strategy | Partially implemented | Partially implemented. The database and backend recovery path worked. Service failover and failback remain open. |
| [REL13-BP03](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp03.html) Test disaster recovery | Partially implemented | Partially implemented. Restored application checks passed. Representative documents and authenticated use remain open. |
| [REL13-BP04](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp04.html) Manage recovery-site drift | Not applicable | Not applicable to standing-site parity. This drill used an on-demand recovery host and the pinned deployed backend. |
| [REL13-BP05](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp05.html) Automate recovery | Partially implemented | Partially implemented. Scripts verified and restored the backup and ran app checks. End-to-end failover orchestration remains open. |

## Competition cutoff and edit eligibility

The official Rules tab closed submissions on **November 30 at 1:00 PM PST**, or **December 1 at 2:30 AM IST**. The event banner showed November 30 at 11:59 PM PST, or December 1 at 1:29 PM IST. The Rules also start judging at the earlier time. Builder Center's FAQ explains that the project freezes at the hackathon end date. The clean-host test began after the formal competition cutoff and is published as follow-up evidence. [Official Rules](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you?tab=rules) · [Builder Center FAQ](https://builder.aws.com/faq)
