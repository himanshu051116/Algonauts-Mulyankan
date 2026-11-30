# Workflow verification

Live checks used the AWS hostname in a clean browser and in a user-provided test session whose displayed role was Administrator. The component lane uses the reviewed local source with synthetic fixtures or mocks. The local suites returned **305 Python tests passed, 3 skipped** and **12 frontend tests passed**, with frontend lint passing. Dedicated applicant and reviewer behavior remains unverified.

| # | Workflow | Live AWS | Supporting evidence |
| --: | --- | --- | --- |
| 1 | Load and navigate | PASS | Chromium rendered the public heading, creator credit and three workflow steps. Creator anchor, sign-in link and return navigation worked. |
| 2 | Registration and login | PASS for login only | Owner signed in through the live form. Workspace displayed Administrator. Registration remains untested. |
| 3 | Logout and sessions | PASS | Reload preserved the authenticated session and role. Sign-out returned to the public home screen. |
| 4 | Role permissions | BLOCKED | Administrator navigation was visible. Applicant and reviewer isolation is unverified. Local `test_access_policy.py` exercised owner, oversight, assigned and unassigned reviewer access. |
| 5 | Proposal creation | BLOCKED | Opened the governed live form and entered clearly marked synthetic proposal details. Final submission requires mandatory attachments, which were blocked by the browser permission gate. |
| 6 | PDF/DOCX uploads | BLOCKED | Prepared six synthetic fixtures and attempted the first attachment through the browser. File access was declined. The package was never sealed and no upload was verified. |
| 7 | Extraction and validation | BLOCKED | Local `test_document.py` checked templates, structured fields, DOCX tables and unsafe packages. Readiness confirmed OCR and scanner availability. |
| 8 | Eligibility screening | BLOCKED | Local `test_rules.py` and `test_critical_recheck.py` covered rule outcomes and rechecks. |
| 9 | Evidence-grounded evaluation | BLOCKED | Local evidence regression, scoring and worker tests ran. No live proposal was processed. |
| 10 | All 23 criteria | BLOCKED | Local seeded rubric and evidence tests are component evidence. No completed live criterion-by-criterion run. |
| 11 | Advisory scoring and abstention | BLOCKED | Local scoring and frontend adapter tests exercised withheld totals, missing evidence and non-approval behavior. |
| 12 | Background jobs | BLOCKED | Live worker and heartbeat were healthy. Local worker recovery, queue and persistence tests exercised synthetic jobs. No live job completion was witnessed. |
| 13 | Submission history | BLOCKED | Administrator navigation displayed zero proposals. Record and version history for a submitted synthetic fixture remain unverified. |
| 14 | Expert review | BLOCKED | Requires assignment and an authorised expert account. Local access and review tests ran. |
| 15 | Report generation and export | NOT TESTED | No signed-in synthetic report was available. |
| 16 | Audit trail and history | BLOCKED | Live history not accessed. Local version and governance tests ran. |
| 17 | Error handling and recovery | PASS | An invalid recovery link produced the recovery error page and its button returned to sign-in. This is a narrow public case. |
| 18 | Unauthorised API access | PASS | Unauthenticated GET to proposal list returned HTTP 401. Public API documentation and metrics returned HTTP 404 through Caddy. |
| 19 | Mobile responsiveness | PASS | Chromium at 375 CSS pixels confirmed no horizontal overflow and usable navigation. |
| 20 | Persistence after controlled restart | NOT TESTED | Live restart withheld. Named Docker volumes and retained gp3 were inspected. |

[Public probes and test logs](evidence/README.md)
