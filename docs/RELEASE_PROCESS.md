# Controlled releases

## Source of truth

Release the reviewed repository commit, not an arbitrary AWS container or an unreviewed working directory. Application source version 0.8.0 is separate from public landing-page revision V8.1. The archived integration files are not the entire deployed application.

## Prepare a candidate

1. Merge a reviewed PR into main and confirm successful repository quality, synthetic recovery and credential history workflows on that exact commit.
2. Open Actions → Prepare verified release → Run workflow from main. Leave Create a GitHub draft release disabled for an artifact-only run.
3. Inspect the source archive, its SHA-256 sidecar, manifest, dependency inventory and verification report. The archive is generated from the allowlisted source and is not guaranteed byte-identical across runs.
4. To create a draft, run the workflow with the explicit draft option enabled. It checks the version from package.json, requires successful checks, and refuses to overwrite an existing tag or release.
5. Review the draft, rights and sensitive material before publishing. Do not call it the running AWS build unless independently verified.

## Deployment and rollback

Record the exact Git revision, source-tree digest, image ID, migration version, release manifest, verification output and health checks. Build in a clean environment. Deploy only authorized components, retain a known-good rollback reference and validate readiness and synthetic workflows after rollout.

## Security scope

The history scanner covers reachable text blobs in available local refs and skips binaries and files above 8 MiB; it does not prove that history is free of every credential. Inspect excluded items and sensitive documents separately. The source verifier checks archive structure and integrity but does not establish identity of live containers.

See [security policy](../SECURITY.md), [deployment guide](PRODUCTION_DEPLOYMENT.md), [frontend provenance](aws-hackathon/frontend-snapshot/README.md) and [recovery benchmark](aws-hackathon/BEFORE_AFTER_BENCHMARK.md).

## Archive integrity controls

The builder validates version syntax and rejects symbolic links and special files in included source paths. The verifier rejects noncanonical member names, special entries and inconsistent archive roots, and cross-checks the SBOM digest against the manifest. A checksum demonstrates integrity relative to the supplied sidecar, not authenticity; obtain packages from an independently trusted release reference.
