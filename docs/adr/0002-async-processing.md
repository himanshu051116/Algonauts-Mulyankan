# ADR 002 — Asynchronous document processing

Status: documented existing design.

Context: extraction, OCR and evaluation can be expensive and variable in duration.

Decision: decouple API submission from background processing using Redis and an ARQ worker. Store durable proposal state in PostgreSQL and document bytes in private object storage. Keep identity separate from evaluation.

Alternatives: inline synchronous processing is simpler but ties up request capacity; fully managed queue and compute services may be useful at larger scale but introduce migration work.

Consequences: worker health and queue behavior require monitoring. The current single-host pilot is not a high-availability architecture.

Reference: [Architecture](../ARCHITECTURE.md) and [AWS architecture](../aws-hackathon/AWS_ARCHITECTURE.md).
