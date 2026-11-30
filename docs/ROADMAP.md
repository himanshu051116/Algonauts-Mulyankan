# Engineering roadmap

This roadmap tracks proposed work, not completion claims or dates.

| Priority | Work | Acceptance criteria |
|---|---|---|
| P0 | Align AWS and Git source | Exact reviewed frontend/backend source, migration and image references match the deployed release |
| P0 | Complete synthetic workflow | Authorized applicant uploads, extraction, evaluation, evidence, report and reviewer role isolation tested |
| P0 | Verify recovery readiness | Independent protected backups, defined recovery objectives and authorized restore rehearsal |
| P1 | Release candidate | Successful checks on main, verified package, owner-approved draft and release record |
| P1 | Repository governance | Required CI, protected main, no force pushes, review policy appropriate to team size |
| P1 | Security validation | History scan plus review of binary assets, dependencies, container images and operational credentials |
| P1 | Model validation | Expert-labelled external data, leakage-safe evaluation and documented calibration/abstention |
| P2 | Observability | Bounded logs, queue/worker metrics, actionable alerts and operational runbook |
| P2 | Frontend integration | Browser regression tests for key user workflows using synthetic data and separate identities |

Prioritize evidence, privacy, reliability and user workflow before visual feature expansion.

See [architecture decisions](adr/README.md) and [AWS readiness report](aws-hackathon/FINAL_READINESS_REPORT.md).
