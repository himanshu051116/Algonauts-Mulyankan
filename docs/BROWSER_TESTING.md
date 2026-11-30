# Browser smoke tests

The repository quality workflow runs a Chromium smoke suite using the production-mode frontend bundle with loopback-only synthetic identity and API responses. It exercises actual UI interactions, not production credentials or records.

Coverage: anonymous sign-in, password visibility, neutral recovery response, invalid recovery link, inactive-account gate, account-status error gate, applicant navigation restrictions, sign-out and a narrow mobile viewport.

All external requests are blocked by the test harness; unexpected service requests and browser exceptions fail the test. The workspace component is keyed by the authenticated identity so changing identities remounts local workspace state instead of carrying state across accounts.

This is not full authenticated backend integration, real email delivery, server authorization verification, upload/evaluation testing or AWS deployment validation. Those require an authorized staging system, test users and synthetic proposals.

To run locally, use the synthetic environment variables and preview command in the repository quality workflow. Install the pinned Playwright test tooling and Chromium, then execute the browser smoke script. Do not point this suite at a real service.

See the [roadmap](ROADMAP.md) for remaining integration coverage.
