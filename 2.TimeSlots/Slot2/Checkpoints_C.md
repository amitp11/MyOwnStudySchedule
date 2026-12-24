# Slot 3 Checkpoints (AWS first; Azure equivalent in one line only)

This is a pool, not a fixed menu. Each question slot in Prompt.md (Q1-Q14) picks from its own part of this pool, and Q4 and Q14 can pick from any hands-on section. If a topic that fits is not listed, add a new ID at the end of the right section during the session and give me the new line in the end-of-session Stats lines.

IDs are used in Stats.md. Pass 1 and Pass 2 take CORE IDs first (see the CORE list at the end). Extended IDs come in late Pass 2 and Pass 3.

## Who needs what (so nothing is missing)

- Cloud engineer: C, N, SEC, W, R, O, DB
- DevOps and SRE: L, B, A, P, D, T, S, G, O, R, SEC
- Java backend developer on AWS: J, DB, H, LLD modules, W
- HLD and LLD interviews: H, W, LLD modules, C, R

## H: HLD concepts (always cloud-neutral first)

- H1 Requirements and capacity estimate (QPS maths, daily active users)
- H2 Components and request flow
- H3 API and data model at high level
- H4 Caching, sharding, replication
- H5 Sync vs async, events
- H6 Consistency and availability trade-offs
- H7 Failures and bottlenecks

## C: AWS services (Azure equivalent in brackets, for the one-line correction)

- C1 EC2 and Auto Scaling (VMs, VM Scale Sets)
- C2 Lambda, ECS/Fargate, EKS (Functions, Container Apps, AKS)
- C3 RDS and Aurora (Azure SQL, Azure Database for PostgreSQL/MySQL)
- C4 DynamoDB (Cosmos DB)
- C5 ElastiCache for Redis (Azure Cache for Redis)
- C6 S3, EBS, EFS (Blob, Managed Disks, Files)
- C7 VPC, subnets, NAT, security groups, NACL (VNet, NSG, NAT Gateway)
- C8 ALB, NLB, Route 53, CloudFront (Application Gateway, Load Balancer, DNS, Front Door)
- C9 API Gateway and PrivateLink (API Management, Private Link)
- C10 SQS, SNS, EventBridge (Service Bus, Event Grid)
- C11 MSK and Kinesis (Event Hubs)
- C12 Step Functions (Logic Apps, Durable Functions)
- C13 IAM roles and policies (Entra ID, RBAC, managed identity)
- C14 Cognito (Entra External ID)
- C15 Secrets Manager, Parameter Store, KMS (Key Vault, App Configuration)
- C16 WAF and Shield (Azure WAF, DDoS Protection)
- C17 CloudWatch, CloudTrail, X-Ray (Monitor, Log Analytics, Application Insights)
- C18 Multi-AZ, multi-region, backup, disaster recovery (Availability Zones, paired regions, Site Recovery)
- C19 Cost control: budgets, Cost Explorer, right-sizing (Cost Management)
- C20 OpenSearch Service for search and geo queries (Azure AI Search)
- C21 Geo options: Redis GEO, DynamoDB geohash keys, OpenSearch geo, Amazon Location Service (Cosmos geospatial, Azure Maps)

## DB: Data on AWS

- DB1 RDS Multi-AZ vs read replicas, failover
- DB2 Aurora in one line, RDS Proxy
- DB3 DynamoDB: partition key design, GSI, hot partitions, capacity modes
- DB4 DynamoDB Streams, TTL, conditional writes
- DB5 S3 storage classes, lifecycle, presigned URLs
- DB6 Caching patterns on ElastiCache: cache-aside, TTL, invalidation
- DB7 Analytics in one line each: Athena, Glue, Firehose
- DB8 Change data capture: DMS, streams, outbox

## N: Networking and edge

- N1 DNS and Route 53 routing policies
- N2 TLS and certificates (ACM): end-to-end vs terminated at the load balancer
- N3 VPC design: public and private subnets, NAT, endpoints, CIDR maths
- N4 L4 vs L7 load balancing on AWS (NLB vs ALB), health checks, sticky sessions
- N5 CDN and caching headers
- N6 VPN, Direct Connect, Transit Gateway in one line
- N7 PrivateLink and VPC endpoints

## L and B: Linux and shell (teach with a tiny example first)

- L1 Files, permissions, ownership: ls -l, chmod, chown
- L2 Processes and signals: ps, top, kill, SIGTERM vs kill -9
- L3 Logs: tail -f, grep, journalctl
- L4 Disk and memory: df, du, free
- L5 Network checks: curl, ss, ping, dig, nc (port open or not)
- L6 systemd services: systemctl status, start, restart, enable
- L7 Text tools in a pipeline: grep, awk, sed, cut, sort, uniq -c
- L8 SSH, keys, scp
- L9 cron
- L10 Java on Linux: jps, jstack, jmap, heap dump, OOM kill
- B1 Bash basics: variables, if, loops, exit codes
- B2 Safe scripts: set -e, quoting, functions
- B3 A small deploy or health-check script

## A: Ansible

- A1 What Ansible is: agentless, inventory, ad-hoc command
- A2 Playbook shape: hosts, become, tasks, modules
- A3 Idempotency: why running twice is safe
- A4 Common modules: package, copy, template, service, file
- A5 Variables, handlers, conditionals
- A6 Roles
- A7 Deploy a Spring Boot jar with Ansible (copy, systemd unit, restart)
- A8 ansible-vault for secrets
- A9 Ansible vs Terraform: configuration vs provisioning

## P: CI/CD

- P1 Pipeline stages: build, test, scan, package, push, deploy
- P2 GitHub Actions YAML: on, jobs, steps, runs-on, uses
- P3 Maven build and test in a pipeline, caching
- P4 Docker build and push to ECR
- P5 Deploy to ECS, EKS or EC2 from a pipeline
- P6 CodeBuild and CodePipeline: buildspec.yml basics (Azure Pipelines equivalent)
- P7 CodeDeploy and appspec.yml basics
- P8 Pipeline access to AWS: OIDC role vs long-lived keys
- P9 Rolling, blue-green, canary, rollback
- P10 Database migration in the pipeline (Flyway)
- P11 Quality gates and image scanning

## G: Git, release and environments

- G1 Git workflow: trunk-based vs gitflow, PR checks
- G2 Versioning and artifacts: semantic versions, ECR tags, CodeArtifact
- G3 Feature flags and dark launches
- G4 GitOps in one line (Argo CD, Flux)
- G5 Environments: dev, stage, prod; config per environment; promotion

## D: Containers and Kubernetes

- D1 Dockerfile and image size (multi-stage)
- D2 JVM in containers: heap settings, memory limits
- D3 Deployment, Service, Ingress
- D4 ConfigMap and Secret
- D5 Probes and graceful shutdown
- D6 Requests, limits, HPA
- D7 StatefulSet and volumes
- D8 Troubleshooting: OOMKilled, CrashLoopBackOff, Pending
- D9 kubectl everyday commands
- D10 Namespaces, RBAC, IAM roles for service accounts (EKS)
- D11 Helm basics
- D12 Ingress controllers and the AWS Load Balancer Controller

## T and S: Infrastructure as code, CLI, IAM

- T1 Terraform basics: provider, resource, plan, apply
- T2 Variables, outputs, modules
- T3 Remote state in S3 with locking
- T4 CloudFormation basics
- S1 AWS CLI and profiles: a few real commands
- S2 IAM policy JSON: allow one action on one resource
- S3 Roles, assume-role, least privilege
- S4 Security group vs NACL (typed rules)

## O: Observability

- O1 Three pillars: logs, metrics, traces
- O2 CloudWatch: logs, metrics, alarms, dashboards
- O3 Structured logging and correlation IDs (MDC in Spring)
- O4 Tracing: X-Ray and OpenTelemetry
- O5 Prometheus and Grafana basics (managed versions on AWS)
- O6 Spring Boot Actuator and Micrometer metrics
- O7 Alert design: symptoms vs causes, alert fatigue, on-call
- O8 Log search: CloudWatch Logs Insights, OpenSearch

## R: Reliability and SRE

- R1 SLI, SLO, SLA and error budget
- R2 Golden signals: latency, traffic, errors, saturation
- R3 Incident response, runbooks, blameless postmortem
- R4 Load testing and capacity planning (k6, JMeter, Gatling)
- R5 Timeouts, retries, backoff, circuit breaker, bulkhead on AWS
- R6 Backups, restore tests, RTO and RPO
- R7 DR patterns: backup-restore, pilot light, warm standby, active-active
- R8 Chaos testing and game days (AWS Fault Injection Service)
- R9 Autoscaling policies: target tracking, step, scheduled; scaling lag
- R10 Toil and automation

## SEC: Security on AWS

- SEC1 Shared responsibility model
- SEC2 Encryption at rest and in transit (KMS, TLS)
- SEC3 Secrets rotation, no secrets in code or images
- SEC4 Audit and detection: CloudTrail, GuardDuty, Security Hub, Inspector
- SEC5 Least privilege, permission boundaries, SCPs, IAM Identity Center
- SEC6 Secure pipeline: SAST, dependency scan, secret scan, image signing
- SEC7 WAF and common web attacks (OWASP) at the edge

## J: Java and Spring on AWS

- J1 Spring Boot on ECS, EKS or EC2: config and profiles
- J2 AWS SDK for Java v2: S3, SQS, DynamoDB clients
- J3 Spring Cloud AWS: SQS listener, S3, parameter store
- J4 Lambda with Java: cold starts, SnapStart, package size
- J5 Connection pools and RDS Proxy: Hikari size vs database max connections
- J6 Graceful shutdown and health checks behind a load balancer
- J7 Testing with Testcontainers and LocalStack
- J8 Config and secrets in Spring: Secrets Manager, Parameter Store
- J9 JVM tuning in containers and GC choice

## W: Architecture

- W1 Well-Architected six pillars
- W2 12-factor app
- W3 Monolith vs microservices trade-offs
- W4 Event-driven patterns: outbox, saga, idempotency, DLQ (SQS, SNS, Kinesis)
- W5 Multi-tenancy and multi-region
- W6 Cost as a design constraint: tagging, right-sizing, Savings Plans in one line

## LLD modules by app (Q6 tables, Q10 Java interfaces)

- Uber: driver matching; trip state machine; fare pricing
- Flipkart: cart and order; inventory reservation; coupons
- Netflix: playback session; watch history; recommendations feed
- Stripe: payment and idempotency; ledger; webhook delivery
- WhatsApp: message delivery and receipts; group chat; presence
- Instagram: post upload; news feed; likes and counters

If an app has little LLD, take the nearest module. Question types: table design (Q6) and interfaces with method signatures (Q10).

## CORE list (Pass 1 and Pass 2 first)

H1-H7; C1-C10, C13, C15, C17, C18, C21; DB1, DB3, DB5, DB6; N1-N3; L1-L7; B1; A1-A4; P1-P6, P8, P9; G1, G5; D1-D5, D8; T1; S1-S3; O1-O3; R1, R2, R3, R5; SEC1-SEC3; J1, J2, J5, J6; W1, W4.

Everything else is extended.

## App focus (defaults for Pass 1 and 2: spreads topics across the six apps)

Adjust with Stats.md and the hands-on levels. Pass 3 is concept-led, not app-led.

- Uber: H1 QPS maths, C21 geo, C5, C11, C4, C8. Hands-on: L1-L3, D1, O1-O2. Also R2, J1
- Flipkart: C3, C10, C9, C20, C8, W4 outbox and saga, DB1, DB6. Hands-on: A1-A4, P1-P3, G1. Also R5, J2, J5
- Netflix: C6, C8, C14, C4, N5, DB5. Hands-on: S1-S3, T1-T2, P4. Also R7, J4
- Stripe: C3, C15, C16, C10, C12, SEC2-SEC3, W4 idempotency. Hands-on: P5, P8-P10, D3-D5. Also R6, J3, J8
- WhatsApp: C9 WebSocket, C4, C10, C11, C7, N1-N4, R9. Hands-on: L5-L7, A5-A7, D6. Also R4, J6
- Instagram: C6, C8, C10, C2, C5, C20, DB3-DB4, R1, W1. Hands-on: B1-B3, O3-O8, T3, L8-L10, G2-G5. Also R3, R8, R10, J7, J9