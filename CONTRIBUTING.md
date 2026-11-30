# Contributing to Mulyankan

## Development setup

Use Node.js 22.16.x, Python 3.12, Docker Compose and a separate development identity provider. Follow the [local setup](README.md#run-locally) and [Windows guide](docs/LOCAL_WINDOWS_RUNTIME.md). Copy the example environment files and supply local-only values; never use production credentials or data.

## Change workflow

1. Create a focused branch from the reviewed source reference. Link an issue or describe the problem and acceptance criteria.
2. Keep API, schema and rubric changes explicit. Add migrations for schema changes; preserve versioned evaluation inputs and audit records.
3. Add regression tests for the behavior changed, including negative cases and unauthorized access where applicable.
4. Run relevant local checks, then open a pull request with a reproduction, evidence, limitations and rollback notes.
5. Merge only after review and required checks. A passing local build is not production deployment proof.

## Verification

From the repository root, run:

```bash
npm ci
npm run lint
npm run build
python -m pip install -r backend/requirements-dev.txt
ruff check backend/app backend/scripts backend/tests migrations/versions migrations/env.py scripts/quality
mypy backend/app
PYTHONPATH=backend pytest -q
python scripts/quality/validate_docs.py
```

For a recovery change, run the [synthetic recovery regression](docs/aws-hackathon/BEFORE_AFTER_BENCHMARK.md). For a release, follow the [controlled packaging procedure](README.md#checks), verify the archive checksum and retain its commit reference.

## Data and evaluation safeguards

Use synthetic fixtures only for public examples. Do not include private proposals, reviewer identities, authentication tokens, or unredacted operational logs. Explain any scoring change against the [evaluation contract](EVALUATION_SYSTEM.md). Do not describe weak-label metrics as agreement with institutional decisions.

## Contribution permissions

No reuse license has been declared. Obtain permission from the rights holder before redistribution or incorporating third-party material.
