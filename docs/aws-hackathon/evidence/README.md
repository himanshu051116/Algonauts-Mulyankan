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
| [Separate CI reproduction CSV](recovery-ci-reproduction.csv) | Actual output rows extracted from the later successful GitHub job; not the original AWS timings |
| [Recovered Well-Architected Review](wa-review-20261130/README.md) | Sanitized 261-practice ledger, 57-capability inventory, original execution transcript extract, citation checks and SHA-256 manifest |
| [December 1 clean-host recovery evidence](AWS_RECOVERY_DRILL_20261201.md) | Post-competition AWS restore results, updated infographic, and targeted Reliability reassessment |

The original Agent Toolkit rows are preserved locally. The recovered export retains every original verdict and links to the archived finding's location. [Original review summary](../OFFICIAL_REVIEW.md) · [Original benchmark](../BEFORE_AFTER_BENCHMARK.md)

## Subsequent GitHub verification

The later source snapshot [45ac4e0](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/45ac4e022d92eca28af2e694a62d29702f0aae9a) passed [repository quality](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197136), [synthetic recovery](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197098) and [credential history scan](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535197020). These CI results are separate from the November 30 AWS probes. They do not establish current live source parity, actual institutional validation or a complete production backup recovery.

[CI reproduction methodology and job link](CI_RECOVERY_REPRODUCTION.md). The full original ledger was unavailable during that final verification. It was recovered and verified against the original AWS inventory and session records for the [public export](wa-review-20261130/README.md).

The [V8.1 installer provenance record](../frontend-snapshot/installer-provenance.json) confirms the archived installer matches the original AWS release object. This does not establish current container or deployed filesystem parity.

## Automated result validation

The recovery workflow now preserves the raw output, a normalized CSV and a machine-readable JSON summary as a short-lived GitHub Actions artifact after verifying all four expected cases across three repetitions. The parser rejects malformed, missing, duplicate or incorrect results. It reports the runner image ID and timings without treating them as production measurements. The historical AWS and later CI CSVs remain unchanged and have regression coverage. Compare the published benchmark only with its matching environment.
