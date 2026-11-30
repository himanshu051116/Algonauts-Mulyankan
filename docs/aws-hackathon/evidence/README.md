# Evidence index

Evidence here is limited to material appropriate for a public repository. The audit working directory also holds the original read-only probes and logs locally. It contains no published credentials, resource access information or private proposal data.

| Evidence | Scope |
| --- | --- |
| [Public probe log](public-probes.txt) | Raw public status, TLS verification result, elapsed seconds and remote IP for the listed routes |
| [Liveness response](liveness.json) | Public health endpoint reporting deployed app version |
| [Browser assertions](browser-checks.txt) | Chromium checks against the live site |
| [Authenticated browser observations](authenticated-smoke.txt) | Administrator sign-in, reload and sign-out plus the declined synthetic attachment gate |
| [Desktop capture](homepage-desktop.png) and [mobile capture](homepage-mobile.png) | Anonymous homepage against the audited AWS hostname |
| [Source provenance](source-provenance.json) | SHA-256 comparison between deployed trees, frozen source export, local source and GitHub |
| [Frontend test output](frontend-suite.txt) | Local Node tests and lint |
| [Backend test outcome](backend-suite.txt) | Local pytest result with machine path excluded |
| [Recovery benchmark output](recovery-benchmark.csv) | Four synthetic PostgreSQL archive cases over three runs on the audited AWS host |

The original Agent Toolkit rows are retained in the local review ledger. See the [review status](../OFFICIAL_REVIEW.md) and [benchmark](../BEFORE_AFTER_BENCHMARK.md).
