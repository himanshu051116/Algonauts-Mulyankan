# Official Well-Architected Review

**Status: partial full-scope run.** Codex used the AWS-owned `aws-well-architected-review` skill, version 5 at revision `a2ba262c1a05b69c0bc3c77ccd86b10f083079d0`. It followed the locally checked-out skill procedure and retrieved the live framework through the official AWS MCP documentation reader. [AWS skill source](https://github.com/aws/agent-toolkit-for-aws/tree/a2ba262c1a05b69c0bc3c77ccd86b10f083079d0/skills/core-skills/aws-well-architected-review)

The validated live framework inventory contains 57 capabilities and 261 best practices. This checkpoint records **72 of 261** assessments across all six workload pillars, including all 28 Operational Excellence practices. Cloud Foundations is in scope and pending. The original practice-by-practice ledger is stored separately from this public summary. The integrity scan found no reviewer-directed instructions embedded in the inspected workload material. [Live AWS framework index](https://docs.aws.amazon.com/wellarchitected/latest/framework/toc-contents.json)

| Pillar | Reviewed / in scope | Observed issue or limitation |
| --- | ---: | --- |
| Operational Excellence | 28 / 28 | The review recorded 20 partial implementations, two practices with missing controls and six that could not be determined. Priority gaps include actionable alerts, operator-view dashboards and trustworthy release provenance. |
| Security | 26 / 52 | Verified public TLS, private S3, scoped EC2 role operations and limited public ingress. Internal transport, outbound network restrictions, role-specific live access, secret rotation and routed security alarms remain gaps. |
| Reliability | 5 / 63 | No verified routine production restoration. The selected recovery-validation change was tested with synthetic fixtures. |
| Performance Efficiency | 5 / 26 | One 24-hour CPU sample is insufficient for rightsizing. Track queue age and guest pressure during representative workloads. |
| Cost Optimization | 4 / 33 | Cost Explorer was available. Workload-specific unmet targets and active budget alerts were not established by this audit. |
| Sustainability | 4 / 14 | The pilot queues work and uses rule-first scoring. Outcome-normalized utilisation and hardware comparisons were unavailable. |
| Cloud Foundations | 0 / 45 | Organization-level controls remain unassessed. |

[Selected Reliability finding](SELECTED_RECOMMENDATION.md) · [Benchmark](BEFORE_AFTER_BENCHMARK.md)

No earlier official review artifact was located in the inspected local project and deployment staging, public repository tree or recent PR titles. Coverage excludes other chats, private repositories, and files the project owner has elsewhere. If an earlier review becomes available, preserve the unmodified source artifact and its coverage before claiming a finding or improvement from it.

The [deployment and security audit](SECURITY_AUDIT.md) documents direct observations. [Evidence handling](evidence/README.md) describes which output can be shared safely.
