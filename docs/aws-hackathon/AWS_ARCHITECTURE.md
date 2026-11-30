# AWS architecture

Observed pilot in **Asia Pacific (Sydney), `ap-southeast-2`**. AWS CloudFormation provisioned one VPC, public subnet, internet gateway, security group, Elastic IP, EC2 instance and instance profile, and two S3 buckets. The application runs on one `t3.small` in a single Availability Zone with a 32 GiB encrypted gp3 volume.

```mermaid
flowchart LR
    Browser["Applicant or reviewer"]
    DNS["adminForge noip.at DNS"]
    Auth["Supabase Auth (external)"]
    subgraph AWS["AWS ap-southeast-2"]
      direction TB
      subgraph VPC["VPC · public subnet · one AZ"]
        subgraph EC2["EC2 t3.small · Docker Compose"]
          Caddy["Caddy · public TLS :443"]
          Web["NGINX · React/Vite app"]
          API["FastAPI API"]
          Redis["Redis · job queue"]
          Worker["ARQ evaluation worker · OCR and ClamAV"]
          DB["PostgreSQL · proposals, reviews and audit"]
          Disk["Encrypted gp3 · Docker volumes"]
          Caddy --> Web --> API
          API --> DB
          API --> Redis
          Redis --> Worker
          Worker --> DB
          DB --- Disk
          Redis --- Disk
        end
      end
      Docs["Private S3 documents"]
      Release["Private S3 release artifacts"]
      Admin["AWS Systems Manager"]
    end
    Browser -. "Resolve hostname" .-> DNS
    Browser -->|"HTTPS"| Caddy
    Browser -->|"Email sign-in and session"| Auth
    Browser <-->|"Presigned document transfer"| Docs
    API --> Docs
    Worker --> Docs
    Admin --> EC2
    Release -->|"Instance role fetches releases"| EC2
```

## Running versions

| Component | Observed |
| --- | --- |
| API | `/health` reports version 0.8.0, production |
| Backend, ARQ worker and migration | Custom image tag `mulyankan-backend:0.8.0-aws`, same observed image content ID |
| Frontend | Custom pilot image, updated separately on 30 November 2026 |
| Edge | `caddy:2.11-alpine` forwarding to NGINX |
| PostgreSQL | 16.16, Alembic revision `20261016_evidence_integrity` |
| Redis | 7.4.12, live `PING` returned `PONG` |
| Storage | Private S3, encryption and Public Access Block observed for both buckets |
| TLS | Let's Encrypt, hostname verified, leaf certificate expiry 26 February 2027 at 16:56:04 UTC |

## Release provenance

The AWS pilot was assembled from a reviewed source export plus an AWS-specific deployment overlay. Its frontend received a separate public-homepage update. The public GitHub checkout at the start of the audit was `128ea500a03f52f3d049ab86a0446f4a11a43e0a`, dated 10 August 2026. It should be treated as source history and a locally runnable reference until a matching, reviewed AWS tag is published. The deployed filesystem and image content IDs were measured from EC2. See [implementation details](IMPLEMENTATION_DETAILS.md).

The app uses Supabase for identity. AWS hosts the application and storage. The pilot does not assert production availability, model validation against institutional decisions, or disaster-recovery guarantees.

## Utilisation and cost

CloudWatch returned 24 hourly CPU datapoints. Their hourly averages averaged 4.13%, and the highest recorded hourly maximum was 19.70%. An instantaneous EC2 check reported 639 MiB host memory used, 1.1 GiB available, and about 9 GiB of the 32 GiB volume in use. The observation window and sample load do not justify rightsizing on their own. The primary recurring cost drivers are EC2, EBS, the public IPv4 address, storage and requests.

A separate 24-hour CloudWatch CPU-credit check returned 24 hourly datapoints with an observed balance of 389.98 to 576.0. This describes the sampled period. Peak intake and queue capacity remain unmeasured. [CPU credit summary](evidence/cpu-credit-24h.json)

The November Cost Explorer query returned estimated account-level net unblended costs across services. The audit did not establish the pilot's billed amount, account credits or Free Tier eligibility. The observed stack has no dedicated load balancer, NAT gateway or managed RDS cluster.

At Sydney public list prices checked on 30 November 2026, the three fixed baseline items total **about USD 25.99 for a 730-hour month** before credits or tax. This is a model of the observed footprint. S3 storage and requests, internet egress, surplus CPU credits, other account resources and any identity subscription are additional variables.

| Resource | Assumption | Monthly list-price estimate |
| --- | --- | ---: |
| EC2 `t3.small`, Linux shared On-Demand | 730 hours at USD 0.0264 per hour | USD 19.27 |
| EBS gp3 | 32 provisioned storage units at USD 0.096 per GB-month | USD 3.07 |
| Public IPv4 address | One address for 730 hours at USD 0.005 per hour | USD 3.65 |

[Sydney AWS Price List response](evidence/sydney-price-list.json) · [AWS public IPv4 pricing](https://aws.amazon.com/vpc/pricing/#Public_IPv4_Address) · [AWS EBS pricing](https://aws.amazon.com/ebs/pricing/)
