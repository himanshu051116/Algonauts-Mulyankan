# Let the Agent Review You — Mulyankan

**Current AWS hackathon submission package | November–December 2026**

This is the entry point for the AWS event. Earlier HackMatrix project reports, presentations and the prototype walkthrough are [historical materials](../HISTORICAL_MATERIALS.md); they do not establish completion of this event's agent review or before-and-after demonstration.

Mulyankan is an AWS-hosted pilot for evidence-grounded preliminary scrutiny of coal research proposals. It applies 23 criteria across six categories on a 100-point framework. The evaluation is advisory and final decisions remain with authorised reviewers.

- [Open the live AWS pilot](https://mulyankan.noip.at/). The public overview is available before sign-in.
- [Architecture and deployment provenance](AWS_ARCHITECTURE.md)
- [Official Agent Toolkit review summary](OFFICIAL_REVIEW.md)
- [Recommendation and acceptance criteria](SELECTED_RECOMMENDATION.md), [implementation details](IMPLEMENTATION_DETAILS.md), and [paired benchmark results](BEFORE_AFTER_BENCHMARK.md)
- [Workflow verification](E2E_TEST_REPORT.md) and [security audit](SECURITY_AUDIT.md)
- [Submission write-up](SUBMISSION_WRITEUP.md), [three-minute script](VIDEO_SCRIPT.md), [readiness report](FINAL_READINESS_REPORT.md), and [submission checklist](SUBMISSION_CHECKLIST.md)
- [Evidence index](evidence/README.md) · [Latest CI reproduction](evidence/CI_RECOVERY_REPRODUCTION.md) · [Final verification record](FINAL_VERIFICATION.md)
- [Verified repository snapshot](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/45ac4e022d92eca28af2e694a62d29702f0aae9a) · [Repository quality](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197136) · [Recovery regression](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197098) · [Credential history scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197020)

## Judge quick path

1. Read the [official review summary](OFFICIAL_REVIEW.md): 261 practices assessed, not 261 passed.
2. Follow [REL09-BP04](SELECTED_RECOMMENDATION.md) to the isolated recovery implementation.
3. Inspect the [raw benchmark](evidence/recovery-benchmark.csv): the catalog-only comparator accepted 6/9 invalid synthetic inputs; the restore-and-digest verifier accepted 0/9, and all three valid trials passed. Correct verdicts improved from 6/12 to 12/12.
4. Reproduce the test: `docker pull postgres:16-alpine`, then `bash scripts/backup/verify-postgres-recovery.sh` from the repository root.
5. Read the [submission narrative](SUBMISSION_WRITEUP.md) and [readiness report](FINAL_READINESS_REPORT.md).

AWS experiment date: November 30, 2026. Subsequent repository hardening and browser smoke tests passed on the pinned main commit above; those checks are separate from the AWS experiment. The results are isolated synthetic tests, not historical production measurements or complete disaster recovery. The public AWS frontend has subsequently been rebuilt separately; exact live-to-repository parity remains unverified. The dedicated public video, full authenticated workflow and confirmed Builder Center receipt remain outstanding.
