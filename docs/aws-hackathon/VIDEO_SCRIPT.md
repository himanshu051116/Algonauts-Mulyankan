# Demo video script

[Primary AWS hackathon video (three-minute format)](https://youtu.be/FuXHGdqV3_o). The owner designated this as the entry video; independent playback and actual runtime remain unverified.

[Extended technical walkthrough (supplementary; longer than three minutes)](https://youtu.be/qs7p3W44f84) is optional context, not the required entry video.

Target duration **2:50**, with ten seconds of margin. The scenes use the signed-out AWS homepage and public repository evidence. Show only the synthetic data and redacted results committed to the [pinned source snapshot](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/45ac4e022d92eca28af2e694a62d29702f0aae9a). This recording must explain the new AWS review and recovery improvement, not reuse the previous HackMatrix demonstration as the entry video.

| Time | Show | Say |
| --- | --- | --- |
| 0:00–0:20 | Public AWS homepage and creator credit | “Mulyankan helps reviewers scrutinise coal R&D proposals and see the evidence behind preliminary findings.” |
| 0:20–0:50 | AWS architecture diagram | “This pilot runs in Sydney. The EC2 application uses private S3 for documents, PostgreSQL for application state, and a Redis queue with a background evaluation worker.” |
| 0:50–1:15 | Public overview and the PostgreSQL box in the diagram | “Mulyankan scores evidence against 23 criteria in six categories. The system can withhold a total when evidence is insufficient, and reviewers make the final decision. PostgreSQL holds proposals, criterion results and the audit trail.” |
| 1:15–1:45 | [Official review](OFFICIAL_REVIEW.md) and [selected finding](SELECTED_RECOMMENDATION.md) | “The AWS Agent Toolkit review identified a Reliability gap. REL09-BP04 calls for testing whether a backup can actually be restored. We found no verified restore routine for the pilot. The baseline experiment checks what an archive catalog alone can establish.” |
| 1:45–2:25 | [Recovery script](../../scripts/backup/verify-postgres-recovery.sh) and [raw test results](evidence/recovery-benchmark.csv) | “I ran both checks on the same synthetic archives in an isolated PostgreSQL container on AWS. The catalog check accepted six of nine invalid archives. Restoring and comparing the records rejected all nine and accepted all three valid archives. This checks the records a recovery would return.” |
| 2:25–2:50 | [Benchmark](BEFORE_AFTER_BENCHMARK.md) and [judge-facing package](README.md) | “The synthetic restore and record check took a median 235 milliseconds. Production recovery time remains unmeasured. The repository links the evidence and lets you rerun the test.” |

Export the dedicated recording, verify it runs three minutes or less, and open the published link in a signed-out browser. The official rules list YouTube, Vimeo, Facebook Video and Youku. [Official event rules](https://builder.aws.com/build/hackathons/7a94862a-95ea-37c2-9644-710d158a1316/let-the-agent-review-you)
