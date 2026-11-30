# Submission write-up draft

Mulyankan helps applicants and technical reviewers run a traceable preliminary check on coal R&D proposals. Applicants upload a document package. The app checks eligibility and supporting evidence before it considers an advisory score. Reviewers can follow the evidence behind a criterion, see where evidence is insufficient, and record their own decisions.

The AWS pilot runs in Sydney on EC2, with a private S3 bucket for proposal files and Systems Manager for administration. PostgreSQL stores application state, Redis queues background jobs, and an ARQ worker extracts and evaluates submissions. Supabase provides identity. The workload uses a 23-criterion, six-category, 100-point framework. [Live public overview](https://mulyankan.noip.at/)

The audit verified public HTTPS, application readiness and rejection of unauthenticated proposal access. The hackathon improvement story needs the original official finding, a selected fix and repeatable before-and-after results. Keep this write-up in draft until those links and the dedicated video are available.
