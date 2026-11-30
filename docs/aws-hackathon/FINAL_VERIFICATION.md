# Final evidence verification — December 1, 2026

This addendum distinguishes fresh verification from earlier audit observations. It does not certify acceptance of the entry.

| Check | Result |
|---|---|
| Official submission portal | Could not retrieve authenticated submission state; acceptance and receipt unconfirmed |
| Code link | Repository visibility confirmed public; exact main snapshot resolves via GitHub integration; independent signed-out browser check unavailable |
| Video | Dedicated public before-and-after link not located; signed-out playback and duration unconfirmed |
| Written summary | Available in this public repository; official Builder Center publication not verified |
| Original agent evidence | Public summary available; original ledger not retrieved for independent inspection or redaction |
| Recovery regression | [Actual CI output reproduced](evidence/CI_RECOVERY_REPRODUCTION.md) |
| Finding status | [Partially remediated](SELECTED_RECOMMENDATION.md), not fully resolved |
| EC2 status | Read-only DescribeInstanceStatus returned running, instance status ok, system status ok |
| Homepage and HTTP readiness | Retrieval unavailable during final check; November 30 audit results remain historical evidence |
| Source provenance | Historical tree hashes available; original V8.1 installer now matches the repository archive byte-for-byte. Exact current running source not verified; see [installer verification](frontend-snapshot/installer-provenance.json). |
| Release | v0.8.0 draft verified at earlier commit a2d73a87d11de268a13e68dc67ca9b94e0ae833e; public release not published at time of check |

## Judge-facing links

- [Live pilot](https://mulyankan.noip.at/)
- [Readiness endpoint](https://mulyankan.noip.at/health/ready)
- [Written summary](SUBMISSION_WRITEUP.md)
- [Pinned tested source](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/651ebf5a03efec02660f1e783cc7037f622358aa)
- [Actual recovery execution](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535871242/job/142261551991)
- [Official event](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you?tab=your-project)

No AWS production mutation, release publication, or portal submission was performed in this verification. A failed external fetch is not evidence of an outage. The primary agent artifact must be recovered from the original review workspace and redacted before any publication; never recreate a transcript and label it original. Do not publish sensitive account data, proposal files or credentials.
