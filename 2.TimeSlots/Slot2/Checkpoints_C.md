# Checkpoints C: cloud and config (hands-on)

## Config (21)

- OS-G1 ThreadPoolTaskExecutor and @Async
- OS-G2 @Scheduled and scheduler pool
- OS-G3 Graceful shutdown
- DB-G1 Datasource, JPA and Hikari
- DB-G2 Multiple databases in one Spring Boot app
- DB-G3 Redis
- DB-G4 Flyway
- NET-G1 Client timeouts and connection pool
- NET-G2 Resilience4j
- NET-G3 Server threads, compression, shutdown
- AUTH-G1 CORS
- AUTH-G2 JWT / OAuth2 resource server
- AUTH-G3 Profiles and secrets
- MQ-G1 Kafka producer
- MQ-G2 Kafka consumer
- MQ-G3 RabbitMQ
- MQ-G4 Error handler and DLT
- CORE-G1 @ConfigurationProperties and profiles
- CORE-G2 Logging
- CORE-G3 Actuator
- SEC-J7 Config: server.ssl properties and a RestClient with a custom truststore

## Linux and bash (13)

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

## Pipelines (15)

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
- P-J1 Jenkinsfile: declarative pipeline, agent, stages, steps
- P-J2 Jenkins: Maven build and test stages, post actions, reports
- P-J3 Jenkins: credentials and environment variables
- P-J4 Jenkins: Docker build, push and deploy stage with approval

## Containers and Kubernetes (12)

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

## Infrastructure as code, CLI, IAM (8)

- T1 Terraform basics: provider, resource, plan, apply
- T2 Variables, outputs, modules
- T3 Remote state in S3 with locking
- T4 CloudFormation basics
- S1 AWS CLI and profiles: a few real commands
- S2 IAM policy JSON: allow one action on one resource
- S3 Roles, assume-role, least privilege
- S4 Security group vs NACL (typed rules)

## Priority list from the old pool (ask these first) 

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