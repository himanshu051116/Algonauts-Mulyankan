# ADR 003 — Isolated recovery verification

Status: documented tested improvement.

Context: an archive catalog can be readable even when its restored content is incomplete or incorrect.

Decision: restore synthetic archives into an isolated PostgreSQL container and compare expected records with a deterministic digest. Exercise valid, missing, truncated and wrong-content cases in CI.

Alternatives: catalog-only verification is insufficient; restoring into production risks real data and is not part of this test.

Consequences: the benchmark demonstrates synthetic restore correctness, not production recovery time or independent backup retention. Operational recovery objectives and a protected-backup rehearsal remain outstanding.

Reference: [Recommendation](../aws-hackathon/SELECTED_RECOMMENDATION.md) and [benchmark](../aws-hackathon/BEFORE_AFTER_BENCHMARK.md).
