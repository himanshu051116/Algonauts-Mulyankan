# ADR 001 — Evidence-first advisory evaluation

Status: documented existing design.

Context: preliminary research scrutiny requires explainable findings and must not fabricate scores when supporting information is missing.

Decision: apply deterministic eligibility checks and evidence contracts before advisory ML; preserve criterion-level evidence and proposal versions; leave final decisions to authorized human reviewers.

Alternatives: unconstrained end-to-end scoring is easier to demonstrate but harder to audit; purely manual review avoids model risk but lacks automated preliminary assistance.

Consequences: abstention is an expected outcome; genuine expert validation remains necessary. Weakly supervised bootstrap metrics do not establish institutional decision agreement.

Reference: [Evaluation contract](../../EVALUATION_SYSTEM.md).
