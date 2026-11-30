# Security and operations audit

This is a non-destructive deployment audit dated 30 November 2026. It does not certify the absence of vulnerabilities.

| Severity | Observation and evidence | Affected component | Recommendation |
| --- | --- | --- | --- |
| High | No EC2 snapshots, AWS Backup plan/protected resource, or DLM policy returned in Sydney. Documents bucket versioning was unset. No restore drill was observed. | PostgreSQL and Redis on one EC2 volume, S3 documents | Establish recovery objectives, independent backups, and synthetic recovery tests. |
| High verification gap | Authenticated applicant and expert flows were not exercised on the AWS pilot. Cross-user isolation has local unit evidence only. | Supabase Auth, FastAPI roles and proposal access | Run synthetic two-applicant, reviewer and administrator checks on authorised accounts. |
| Medium | One EC2 host and one Availability Zone run edge, API, worker and stores. | Pilot availability | Keep the pilot scope explicit and set recovery targets before expanding use. |
| Medium | Production HTTPS was valid and HTTP redirected, but the homepage response omitted HSTS. | Caddy and NGINX at public edge | Evaluate a hostname-scoped HSTS policy with a reversible rollout. |
| Medium | Security group ingress allows public TCP 80 and 443 only. SSH, DB and Redis have no public security-group ingress. Egress is unrestricted. | EC2 network and instance role | Document outbound dependencies, pin policy scope where practical and monitor abnormal egress. |
| Medium | No additional trail appeared in the trail inventory request. That does not exclude CloudTrail Event History or external logging. Docker log counts are not central monitoring. | Cloud audit, service observability | Establish tenant-appropriate log retention and alarms for error, backup and job conditions. |
| Medium verification gap | Live access control was checked on the unauthenticated proposal list. No independent perimeter rate-limit or resource-exhaustion test was run. | Reverse proxy and application | Verify throttling and bounded worker concurrency on synthetic staging traffic. |
| Low | npm audit returned zero production advisories for the reviewed local JavaScript lockfile. This does not cover Python, OS and image packages or imply ongoing safety. | Build and dependencies | Scan actual immutable images and Python lock inputs in CI. |
| Medium | The public repository's frontend lockfile initially returned five high and nine moderate advisory entries. An in-range lockfile update reduced this to zero high or critical entries and two moderate entries involving React Router. Frontend lint and build passed. | Judge-facing branch | The remaining advisory remediation calls for a router major-version migration. The lockfile update has not been deployed to AWS. |

### Verified controls

- EC2 requires IMDSv2. The application instance role supplies temporary credentials for the AWS storage path. Both S3 buckets report all four Public Access Block settings and `AES256` default encryption. Live S3 CORS permits GET, PUT and HEAD for the hostname and Elastic IP origins.
- Caddy terminates TLS and rejects direct access to `/docs`, `/redoc`, `/openapi.json` and `/metrics`. NGINX sent CSP, content-type, permissions, referrer and framing protections for the homepage.
- The unauthenticated proposal list returned 401. Local tests exercised role denials, upload checks, worker retries and database migrations. SQL injection, cross-user access on the live system, and load or failure testing remain unverified.
- A limited scan of the tracked GitHub snapshot found no private-key, AWS access-key ID, GitHub classic token or Supabase secret-key patterns. This screening did not cover all possible token formats, commit history, or the full content of binary assets.
- A read-only live query confirmed the PostgreSQL version and migration revision, Redis PONG, worker readiness, OCR and malware scanning. Log output was limited to aggregate pattern counts. Database contents, passwords and proposal documents were excluded.
