# Let the Agent Review You — Mulyankan

For this AWS hackathon, we reviewed our existing research-scrutiny application with Codex and the AWS Agent Toolkit. We chose a reliability finding that mattered to our application: whether a backup could restore the correct proposal and evaluation records.

**261 practices assessed · REL09-BP04 · 6/12 to 12/12 correct synthetic recovery verdicts.**

[Watch our three-minute AWS hackathon demo](https://youtu.be/FuXHGdqV3_o) · [Live AWS pilot](https://mulyankan.noip.at/) · [Public workspace](https://mulyankan.noip.at/workspace) · [Reviewer guide](https://mulyankan.noip.at/review.html) · [Our written submission](SUBMISSION_WRITEUP.md) · [Official event](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you)

![Mulyankan AWS architecture, scaled synthetic recovery evidence and reported replacement-host rehearsal](evidence/Mulyankan_Infographic_QR_Fixed.png)

## Review, implementation and results

| Step | Evidence |
|---|---|
| Understand the workload | [Observed architecture](AWS_ARCHITECTURE.md) |
| Read the agent assessment | [Official review summary](OFFICIAL_REVIEW.md) |
| Understand the finding | [REL09-BP04 and partial remediation](SELECTED_RECOMMENDATION.md) |
| Inspect the fix | [Implementation details](IMPLEMENTATION_DETAILS.md) |
| Compare outcomes | [AWS experiment](BEFORE_AFTER_BENCHMARK.md) · [Raw AWS results](evidence/recovery-benchmark.csv) |
| Reproduce | [Recovery script](../../scripts/backup/verify-postgres-recovery.sh) · [CI reproduction](evidence/CI_RECOVERY_REPRODUCTION.md) |
| Inspect later verification | [Pinned source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/89bc68310ddc3fd77bc8cc9733ef1c36973c8f8e) · [Quality CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46548051139) · [Recovery CI](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46548051063) · [History scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46548051147) |

To reproduce the synthetic test, pull `postgres:16-alpine` and run `bash scripts/backup/verify-postgres-recovery.sh` from the repository root.

## Video evidence

- [Primary AWS submission video (three-minute format)](https://youtu.be/FuXHGdqV3_o) — designated by the project owner; independent playback and runtime verification remain pending.
- [Extended technical walkthrough (supplementary; longer than three minutes)](https://youtu.be/qs7p3W44f84) — optional context only, not the required submission video.

## Supporting documentation

[Workflow verification](E2E_TEST_REPORT.md) · [Security audit](SECURITY_AUDIT.md) · [Evidence index](evidence/README.md) · [Frontend installer provenance](frontend-snapshot/README.md) · [Recording script](VIDEO_SCRIPT.md) · [Readiness report](FINAL_READINESS_REPORT.md) · [Submission checklist](SUBMISSION_CHECKLIST.md) · [Final verification](FINAL_VERIFICATION.md)

The November 30 AWS benchmark and later CI reproduction use isolated synthetic records. They demonstrate partial remediation, not a production recovery guarantee. The owner-supplied [YouTube demo](https://youtu.be/FuXHGdqV3_o) is linked above; signed-out playback and duration remain independently unverified. The original agent ledger, exact deployment parity and official entry receipt remain unconfirmed. [HackMatrix materials](../HISTORICAL_MATERIALS.md) are preserved separately.
