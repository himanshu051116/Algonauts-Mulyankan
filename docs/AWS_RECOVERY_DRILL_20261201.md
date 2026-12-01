# AWS replacement-host recovery — December 1, 2026

This is a dated engineering follow-up after the initial Builder Center publication, not a replacement for the original November 30 experiment. Competition eligibility for later edits is subject to the event rules.

## Independently inspected configuration

Read-only AWS S3 API inspection on December 1 confirmed a separate backup bucket in ap-southeast-2, default SSE-S3 AES-256 encryption, enabled versioning, Object Lock with default GOVERNANCE retention of 30 days, all four public access block settings enabled, and two stored object versions. The bucket is in the workload account and Region. Governance retention can be bypassed by appropriately authorised principals. Object contents were not downloaded or inspected.

## Team-reported recovery exercise

The team reports that the first manual PostgreSQL backup succeeded, daily backup scheduling was configured (first scheduled execution due December 2 at 08:47 IST), and backup and restore permissions were separated. The team reports restoring the live snapshot on a fresh EC2 host, matching schema and row counts, passing eight application readiness checks, rejecting anonymous proposal API access, receiving HTTP 200 from the existing live site after the drill, and removing the temporary host.

| Measure | Reported result |
| --- | ---: |
| Backup age at simulated incident | 7 min 3.4 sec |
| Incident to verified database recovery | 9 min 14.6 sec |
| Incident to passing application smoke tests (including two retries) | 10 min 5.8 sec |
| Application readiness checks | 8/8 |

The original local RECOVERY_DRILL_REVIEW.md and timestamped execution logs were not available for independent inspection when this summary was prepared. These measurements and the reported reassessment of 10 Reliability practices are team-reported, pending publication of sanitised primary evidence. No individual check names, timestamps or practice verdicts are inferred.

## Scope and limitations

The snapshot contained two users and zero proposals. This exercise does not verify proposal-document recovery, production sign-in, public traffic failover, or SHA-256 verification of populated live records. Backup age is not a guaranteed RPO; readiness duration is not a guaranteed service RTO. Cross-account/Region recovery and recurring successful backup execution remain to be demonstrated. REL09-BP04 remains partially remediated.

## Related verified evidence

- [Original AWS experiment](aws-hackathon/BEFORE_AFTER_BENCHMARK.md)
- [Scaled synthetic benchmark](RECOVERY_DRILLS.md)
- [Merged PR #24](https://github.com/himanshu051116/Algonauts-Mulyankan/pull/24)
- [Passing repository quality workflow](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46582405667)

The synthetic SHA-256 benchmark and the team-reported AWS replacement-host exercise are separate tests with different validation scopes.
