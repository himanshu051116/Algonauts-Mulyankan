# Security policy

## Scope and status

Mulyankan is a pilot decision-support application. The repository version is 0.8.0; the public AWS deployment has separately tracked revisions. No formal security certification, service-level commitment or supported-version guarantee has been established.

## Report a vulnerability privately

Use GitHub private vulnerability reporting if it is enabled for this repository. Otherwise contact a project maintainer privately through the maintainer's published contact channel. Do not create a public issue containing credentials, private proposal data, a working exploit against the live deployment or information about a real applicant.

Include the affected version or commit, component, minimal synthetic reproduction, observed impact, and proposed mitigation if known. Redact secrets and personal information. Coordinate verification with the owner; do not test against other users or production data without authorization.

## Handling credentials and releases

- Store credentials outside Git and use environment-specific, least-privilege access.
- Rotate exposed credentials promptly; removing a value in a new commit does not erase it from history.
- Check dependencies and run the controlled release builder and independent archive verifier.
- Keep versioned evidence, private records and deployment logs outside public release artifacts.
- Use synthetic data for recovery tests; never restore test archives into the live database.

See [security audit](docs/aws-hackathon/SECURITY_AUDIT.md), [release validation](docs/FINAL_RELEASE_VALIDATION.md), and [production deployment](docs/PRODUCTION_DEPLOYMENT.md). Automated checks reduce risk but do not prove the entire repository, history, or deployment is free of vulnerabilities.
