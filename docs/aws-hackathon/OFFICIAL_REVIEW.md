# Official Well-Architected Review

Codex used the AWS-owned `aws-well-architected-review` skill, version 5 at revision `a2ba262c1a05b69c0bc3c77ccd86b10f083079d0`. It retrieved the live framework through the official AWS MCP documentation reader. [AWS skill source](https://github.com/aws/agent-toolkit-for-aws/tree/a2ba262c1a05b69c0bc3c77ccd86b10f083079d0/skills/core-skills/aws-well-architected-review)

The run assessed **261 of 261 practices** across 57 capabilities, including all six workload pillars and Cloud Foundations. All ten fixed-sample opening and tail citations matched the re-read source pages. Some unsampled ledger fields use short source references or workload observations. The original ledger is retained separately from this public summary. The integrity scan found no reviewer-directed instructions embedded in the inspected workload material. [Live AWS framework index](https://docs.aws.amazon.com/wellarchitected/latest/framework/toc-contents.json)

| Pillar | Reviewed / in scope | Observed issue or limitation |
| --- | ---: | --- |
| Operational Excellence | 28 / 28 | The review recorded 20 partial implementations, two practices with missing controls and six that could not be determined. Priority gaps include actionable alerts, operator-view dashboards and trustworthy release provenance. |
| Security | 52 / 52 | Verified public TLS, private S3, scoped EC2 role operations and limited public ingress. The review recorded 38 partial implementations and 14 practices with insufficient evidence. Priority gaps include release integrity, internal transport, role isolation, data handling and security monitoring. |
| Reliability | 63 / 63 | The synthetic restore check passed. The review recorded 39 partial implementations, nine missing controls, three inapplicable practices and 12 with insufficient evidence. Independent production recovery copies and a complete timed recovery drill remain high-priority gaps. |
| Performance Efficiency | 26 / 26 | CPU and burst-credit samples describe the running host, and the archive benchmark describes the isolated restore step. Review and upload latency, connection pressure, and peak queue throughput remain unmeasured. |
| Cost Optimization | 33 / 33 | The observed EC2, EBS and public IPv4 footprint models to USD 25.99 per 730-hour month at Sydney list prices. Actual pilot charges, credit eligibility and workload-specific budget alerts remain unverified. |
| Sustainability | 14 / 14 | The pilot queues work and uses rule-first scoring. Resource use per completed evaluation, workload emissions and a representative demand baseline were unavailable. |
| Cloud Foundations | 45 / 45 | Confirmed member-account placement and an inherited organization restriction. Independent workload backups and protected audit retention were not verified. The audit role could not read certain security-service and account-contact configurations. |

[Selected Reliability finding](SELECTED_RECOMMENDATION.md) · [Benchmark](BEFORE_AFTER_BENCHMARK.md)

No earlier Agent Toolkit review artifact was located in the inspected local project, deployment staging, public repository, recent pull requests or recent items from three related project chats. The existing October engineering recheck and its original test evidence remain in the reviewed source. The search did not cover every conversation, private repository or file the project owner may hold.

The [deployment and security audit](SECURITY_AUDIT.md) documents direct observations. [Evidence handling](evidence/README.md) describes which output can be shared safely.
