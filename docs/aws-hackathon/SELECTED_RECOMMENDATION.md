# Selected recommendation

**Finding REL09-BP04, Reliability:** perform periodic recovery to verify backup integrity. The official Agent Toolkit reader returned the complete best-practice page in the full-scope review's first batch. The baseline ledger marked the practice **Not Implemented**, with High impact-based risk for the single-host database and no verified restore routine. [AWS practice](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel09-bp04.html)

AWS returned zero owned EBS snapshots, AWS Backup plans or protected resources, and DLM policies in the inspected Region. A local-only manual backup script existed. The audit found no routine that demonstrated that a restore produced complete and correct application records.

The selected change adds an isolated PostgreSQL recovery rehearsal and CI workflow. It compares restored rows against a known fixture digest and times verification. It has no credentials, network path or data mounts for the live database.

## Post-change assessment — partial remediation

The documented baseline status was Not Implemented. The repository now provides repeatable synthetic restore-and-digest validation. All twelve verdicts matched expectations in the November 30 AWS experiment and the later GitHub CI reproduction. This is a retrospective evidence-based status, not a new official Agent Toolkit assessment or evidence that REL09-BP04 is fully satisfied.

Residual high-impact risk remains: independent workload backups, production-scale recovery, retention, RTO/RPO and recovery of the complete service have not been demonstrated. See [CI reproduction evidence](evidence/CI_RECOVERY_REPRODUCTION.md).

## Acceptance criteria and status

1. Recover the expected synthetic parent and dependent rows in an empty PostgreSQL 16 destination. Passed.
2. Reject missing, truncated and wrong-content archives over three comparable repetitions. Passed.
3. Record the verification time and remove the isolated container. Passed.

Production recovery still requires retention and recovery objectives, protected backups and an authorised restore rehearsal. [Implementation](IMPLEMENTATION_DETAILS.md) · [Results](BEFORE_AFTER_BENCHMARK.md)
