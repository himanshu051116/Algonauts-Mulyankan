# Recovered Mulyankan Well-Architected Review

Codex ran version 5 of the AWS Agent Toolkit Well-Architected Review skill on November 30, 2026. The preserved ledger covers **261 practices across 57 capabilities** in six workload pillars and the Cloud Foundations appendix. Run `20261130T100511Z-6k3m` started at **10:05:11 UTC**. The framework inventory was recorded at **10:07:19 UTC**. [AWS skill at the recorded revision](https://github.com/aws/agent-toolkit-for-aws/tree/a2ba262c1a05b69c0bc3c77ccd86b10f083079d0/skills/core-skills/aws-well-architected-review) · [AWS framework index](https://docs.aws.amazon.com/wellarchitected/latest/framework/toc-contents.json)

| Public artifact | What it preserves |
| --- | --- |
| [Practice ledger](practice-ledger.csv) | All 261 original practice IDs, AWS citations, verdicts, risk levels, evidence locations and recorded retrieval metadata |
| [Capability inventory](capabilities.csv) | All 57 capability IDs with pillar or appendix and archived AWS citation |
| [Verification record](verification.json) | Exact coverage, matching verdicts, archived index checks and the original citation spot-check |
| [Execution transcript extract](session-transcript.json) | UTC, event descriptions, record numbers and SHA-256 hashes for selected original Codex records |
| [Original SHA-256 manifest](original-sha256.json) | Byte lengths and hashes for the preserved private originals and the historical prefix of the Codex session |
| [Recovery evidence and later reassessments](../AWS_RECOVERY_DRILL_20261201.md) | Original finding, original synthetic benchmark, later synthetic verification and the post-competition clean-host result |

## Verification and public scope

The 69 private ledger shards contained 261 unique practice IDs. Each practice URL matched the archived AWS index, reassembled from its four original reader responses. All 261 verdicts and risk ratings matched the saved review report. The contemporaneous spot-check records **10 of 10** matching outcome and tail citations and same-length rereads. The CSV also identifies the **49 practices** for which the recovered session contains matching URL and page-length metadata from the original reader. Those checks establish recorded coverage and citation consistency. Assessment judgments are Codex's review of Mulyankan using the AWS skill.

`original_evidence_ref` is the exact shard and heading line in the preserved private ledger. The export includes a source-type label where the original supplied one and related files where a reference resolves in the pinned public source. A related path helps readers inspect the code, and the original review also examined local and live sources. [Pinned public source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/89bc68310ddc3fd77bc8cc9733ef1c36973c8f8e)

The original report, ledger, and session records remain locally retained. This public export contains selected fields and sanitized descriptions. It omits detailed private observations, account and resource identifiers, credentials, proposal content, and the raw mixed-session log. The manifest hashes the original bytes. A sanitized derivative will naturally have a different digest.

## Recovery gaps in the archive

The available transcript includes time-stamped skill, inventory, documentation-reader, shard, spot-check and report records. Some original tool outputs were summarized or truncated. A complete byte-for-byte capture of every original documentation response was unavailable. The original ledger records 261 retrievals and the ten sampled rereads, while [the verification file](verification.json) gives the independently matchable subset from the recovered session. The archive also lacks an AWS-signed attestation and a timestamp for each individual verdict. The public export preserves what was found without supplying replacements for missing historical records.
