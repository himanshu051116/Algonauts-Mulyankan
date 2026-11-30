# Implementation details

## Verified pilot release

- Original source export SHA-256 `1afb823802e79aa30756bff935155cd33a2ec1c005fd76ccdf059ac8be2f8d3b`.
- AWS bundle adds CloudFormation, Caddy, Compose overrides, native IAM-role S3 access, and the AWS worker wrapper. The live backend and worker report the same image content ID. The migration container is one-shot.
- Frontend was rebuilt independently on 30 November 2026. The running image and deployed source are measured separately from the default branch. The deployed frontend displays the public project introduction and creator credit, with an explicit sign-in link.
- Public code at audit start `128ea500a03f52f3d049ab86a0446f4a11a43e0a` differed from AWS in all three compared trees. Live frontend source matched current local `src`. Live migrations matched the reviewed export and local migrations. The running backend source tree differed from both the frozen export and the local reviewed `backend/app` tree. This is why the 305 local tests are not attributed to the live image. [Tree hashes](evidence/source-provenance.json)

## Recovery verification change

The recovery drill runs independently from the application or database containers. It builds a fixture of two proposals and 46 evaluation rows, writes PostgreSQL custom archives, restores into an empty database, and compares a reproducible SHA-256 digest of ordered rows. The four cases repeat three times.

- [Executable recovery drill](../../scripts/backup/verify-postgres-recovery.sh)
- [Regression workflow](../../.github/workflows/postgres-recovery.yml)
- [Benchmark and limitations](BEFORE_AFTER_BENCHMARK.md)

Systems Manager invoked the script using the cached PostgreSQL 16 image inside a new networkless container. It had 0.5 CPU, 256 MiB memory, tmpfs storage, and no live database credentials or mounts. Cleanup was verified. The merged default-branch workflow runs on pushes, pull requests, manual dispatch and a declared monthly schedule. The latest inspected main-branch run reproduced all twelve expected verdicts. See [CI reproduction evidence](evidence/CI_RECOVERY_REPRODUCTION.md). Removing the script and workflow rolls back the test harness without an application restart.
