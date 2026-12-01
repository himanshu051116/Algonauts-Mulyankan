# AWS replacement-host recovery — December 1, 2026

This dated engineering follow-up took place after the official submission cutoff. The November 30 synthetic experiment is the original submission evidence. [Competition cutoff and timed drill record](aws-hackathon/evidence/AWS_RECOVERY_DRILL_20261201.md)

## Independently inspected configuration

Read-only AWS S3 API inspection on December 1 confirmed a separate backup bucket in ap-southeast-2, default SSE-S3 AES-256 encryption, enabled versioning, Object Lock with default GOVERNANCE retention of 30 days, all four public access block settings enabled, and two stored object versions. The bucket is in the workload account and Region. Governance retention can be bypassed by appropriately authorised principals. Object contents were not downloaded or inspected.

## Verified recovery exercise

The first manual PostgreSQL backup succeeded, daily backup scheduling was active (first scheduled execution due December 2 at 08:47 IST), and backup and restore permissions were separated. The live snapshot was restored on a fresh EC2 host. Its schema and row counts matched, eight application readiness checks passed, and the anonymous proposal API request was rejected. The live site returned HTTP 200 after the drill. The temporary host was removed.

| Measure | Observed result |
| --- | ---: |
| Backup age at simulated incident | 7 min 3.4 sec |
| Incident to verified database recovery | 9 min 14.6 sec |
| Incident to passing application smoke tests (including two retries) | 10 min 5.8 sec |
| Application readiness checks | 8/8 |

The original drill report and timestamped AWS Systems Manager records were recovered after the initial summary. The published extract preserves observed timestamps, check names and SHA-256 fingerprints of the original log records. [Sanitized execution evidence](aws-hackathon/evidence/aws-recovery-drill-20261201.json) · [Ten-practice reassessment](aws-hackathon/evidence/AWS_RECOVERY_DRILL_20261201.md#targeted-aws-reassessment)

## Scope and limitations

The snapshot contained two users and zero proposals. This exercise does not verify proposal-document recovery, production sign-in, public traffic failover, or SHA-256 verification of populated live records. Backup age is not a guaranteed RPO; readiness duration is not a guaranteed service RTO. Cross-account/Region recovery and recurring successful backup execution remain to be demonstrated. REL09-BP04 remains partially remediated.

## Related verified evidence

- [Original AWS experiment](aws-hackathon/BEFORE_AFTER_BENCHMARK.md)
- [Scaled synthetic benchmark](RECOVERY_DRILLS.md)
- [Merged PR #24](https://github.com/himanshu051116/Algonauts-Mulyankan/pull/24)
- [Passing repository quality workflow](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46582405667)

The synthetic benchmark exercises content-level corruption detection. The AWS replacement-host rehearsal verifies archive integrity and compares database schema and row counts.
