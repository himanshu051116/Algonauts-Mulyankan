# Demo video script

Target duration **2:50**, allowing ten seconds below the stated three-minute maximum. Use a synthetic proposal and pre-approved demonstration identities. Keep account details, proposal identifiers, tokens and email inboxes out of view.

| Time | Show | Say |
| --- | --- | --- |
| 0:00–0:20 | Public AWS homepage and creator credit | “Mulyankan helps reviewers scrutinise coal R&D proposals and see the evidence behind preliminary findings.” |
| 0:20–0:50 | AWS architecture diagram | “This pilot runs in Sydney. The EC2 application uses private S3 for documents, PostgreSQL for application state, and a Redis queue with a background evaluation worker.” |
| 0:50–1:15 | Synthetic fixture and captured score or abstention | “The rubric uses 23 criteria in six categories. Evidence is visible, and the system can withhold a total when the proposal lacks sufficient evidence. Reviewers make the final decision.” |
| 1:15–1:45 | Official review coverage and the selected finding | “In the Reliability pillar, REL09-BP04 calls for testing backup recovery. The audit found no verified restoration routine for this workload.” Show the coverage checkpoint. |
| 1:45–2:25 | Recovery test, diff and paired observations | “I ran both checks against the same synthetic archives in isolated PostgreSQL on AWS. Listing the catalog accepted six of nine invalid cases. Restoring and comparing the data rejected all nine and restored all three valid cases.” |
| 2:25–2:50 | Results, limits, repo and live homepage | “The repository links the AWS architecture, review evidence, results, and known limitations.” Name any remaining validation limits in the recording. |

Do not use the older portfolio walkthrough as the dedicated hackathon video. Time the final exported file and test the judge link in a signed-out browser.
