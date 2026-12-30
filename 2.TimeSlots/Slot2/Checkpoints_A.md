# Checkpoints A: quiz topics (multiple choice only)

## HLD (High-Level Design) (7)

- H1 Requirements and capacity estimate (QPS maths, daily active users)
- H2 Components and request flow
- H3 API and data model at high level
- H4 Caching, sharding, replication
- H5 Sync vs async, events
- H6 Consistency and availability trade-offs
- H7 Failures and bottlenecks

## Cloud services and architecture (27)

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
- W1 Well-Architected six pillars
- W2 12-factor app
- W3 Monolith vs microservices trade-offs
- W4 Event-driven patterns: outbox, saga, idempotency, DLQ (SQS, SNS, Kinesis)
- W5 Multi-tenancy and multi-region
- W6 Cost as a design constraint: tagging, right-sizing, Savings Plans in one line

## Data (22)

- DB1 RDS Multi-AZ vs read replicas, failover
- DB2 Aurora in one line, RDS Proxy
- DB3 DynamoDB: partition key design, GSI, hot partitions, capacity modes
- DB4 DynamoDB Streams, TTL, conditional writes
- DB5 S3 storage classes, lifecycle, presigned URLs
- DB6 Caching patterns on ElastiCache: cache-aside, TTL, invalidation
- DB7 Analytics in one line each: Athena, Glue, Firehose
- DB8 Change data capture: DMS, streams, outbox
- DB-K1 ACID
- DB-K2 Isolation levels and anomalies
- DB-K3 Index types and when unused
- DB-K4 Query plan and slow queries
- DB-K5 Normalization vs denormalization
- DB-K6 Optimistic vs pessimistic locking
- DB-K7 Replication and sharding
- DB-K8 SQL vs NoSQL
- DB-K9 Caching strategies and invalidation
- DB-K10 Transaction propagation and proxies
- SQL-K1 Join types and where rows disappear (inner, left, anti-join, self-join)
- SQL-K2 WHERE vs HAVING, GROUP BY rules, NULL behaviour
- SQL-K3 Window functions: ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD
- SQL-K4 CTE vs subquery, EXISTS vs IN

## Networking (17)

- N1 DNS and Route 53 routing policies
- N2 TLS and certificates (ACM): end-to-end vs terminated at the load balancer
- N3 VPC design: public and private subnets, NAT, endpoints, CIDR maths
- N4 L4 vs L7 load balancing on AWS (NLB vs ALB), health checks, sticky sessions
- N5 CDN and caching headers
- N6 VPN, Direct Connect, Transit Gateway in one line
- N7 PrivateLink and VPC endpoints
- NET-K1 DNS, TCP, TLS request journey
- NET-K2 HTTP/1.1, HTTP/2, HTTP/3
- NET-K3 Methods, status codes, idempotency
- NET-K4 L4 vs L7 load balancing and CDN
- NET-K5 WebSocket, SSE, long polling
- NET-K6 REST vs gRPC vs GraphQL
- NET-K7 Timeouts and connection pooling
- NET-K8 Retry, backoff, jitter
- NET-K9 Circuit breaker and bulkhead
- NET-K10 Rate limiting algorithms

## Security (21)

- SEC1 Shared responsibility model
- SEC2 Encryption at rest and in transit (KMS, TLS)
- SEC3 Secrets rotation, no secrets in code or images
- SEC4 Audit and detection: CloudTrail, GuardDuty, Security Hub, Inspector
- SEC5 Least privilege, permission boundaries, SCPs, IAM Identity Center
- SEC6 Secure pipeline: SAST, dependency scan, secret scan, image signing
- SEC7 WAF and common web attacks (OWASP) at the edge
- AUTH-K1 Authentication vs authorization
- AUTH-K2 JWT vs session
- AUTH-K3 OAuth2 and OIDC flows
- AUTH-K4 XSS, CSRF, CORS
- AUTH-K7 API versioning and design
- AUTH-K8 Spring Security filter chain
- SEC-K1 Hashing vs HMAC vs encryption; why MD5 and SHA-1 are out
- SEC-K2 Password storage in Java: BCrypt or Argon2, salt, cost factor
- SEC-K3 Symmetric vs asymmetric (AES-GCM, RSA), signatures, JWT HS256 vs RS256, key rotation
- SEC-K4 SecureRandom vs Random
- SEC-K5 TLS and mTLS in Java: keystore vs truststore, certificate expiry, handshake errors
- SEC-K6 Common Java vulnerabilities: SQL injection, SSRF, XXE, path traversal
- SEC-K7 Insecure deserialization: ObjectInputStream, Jackson default typing
- SEC-K8 Secrets and dependencies: no secrets in code or logs, Vault or Key Vault, Log4Shell, dependency scanning

## Threads and OS (Operating System) (10)

- OS-K1 Process vs thread, context switch
- OS-K2 CPU-bound vs IO-bound, pool sizing
- OS-K3 Thread states and lifecycle
- OS-K4 Platform vs virtual threads
- OS-K5 Race condition and atomicity
- OS-K6 volatile, synchronized, happens-before
- OS-K7 Deadlock, livelock, starvation
- OS-K8 Locks: ReentrantLock, ReadWriteLock
- OS-K9 Concurrent collections
- OS-K10 ThreadLocal and its risks

## Messaging (10)

- MQ-K1 Queue vs topic
- MQ-K2 Delivery semantics
- MQ-K3 Kafka partitions and ordering
- MQ-K4 Consumer groups, offsets, rebalance, lag
- MQ-K5 Replication, ISR, acks
- MQ-K6 Idempotent producer and transactions
- MQ-K7 Retry, DLQ, poison message
- MQ-K8 Outbox pattern
- MQ-K9 Saga
- MQ-K10 Kafka vs RabbitMQ

## Core Java, Spring and streams (21)

- CORE-K1 OOP and SOLID
- CORE-K2 equals and hashCode
- CORE-K3 Immutability and String pool
- CORE-K4 HashMap internals
- CORE-K5 List, Set, Map choices
- CORE-K6 Generics and wildcards
- CORE-K7 Checked vs unchecked exceptions
- CORE-K8 JVM memory areas
- CORE-K9 Garbage collection and memory leaks
- CORE-K10 Class loading
- CORE-K11 Java 8 to 21 features
- CORE-K12 IoC, DI and bean scopes
- CORE-K13 Bean lifecycle
- CORE-K14 AOP and proxies
- CORE-K15 Spring Boot auto-configuration
- CORE-K16 Microservice patterns
- CORE-K17 Unit vs integration testing
- STR-K1 Lazy evaluation, intermediate vs terminal, a stream is used once
- STR-K2 map vs flatMap, short-circuit operations
- STR-K3 Collectors: groupingBy with downstream, toMap duplicate keys, partitioningBy
- STR-K4 Parallel streams: when not to use, shared state, common pool

## Operations: reliability, observability, Git, Java on AWS, Ansible (35)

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
- O1 Three pillars: logs, metrics, traces
- O2 CloudWatch: logs, metrics, alarms, dashboards
- O3 Structured logging and correlation IDs (MDC in Spring)
- O4 Tracing: X-Ray and OpenTelemetry
- O5 Prometheus and Grafana basics (managed versions on AWS)
- O6 Spring Boot Actuator and Micrometer metrics
- O7 Alert design: symptoms vs causes, alert fatigue, on-call
- O8 Log search: CloudWatch Logs Insights, OpenSearch
- G1 Git workflow: trunk-based vs gitflow, PR checks
- G2 Versioning and artifacts: semantic versions, ECR tags, CodeArtifact
- G3 Feature flags and dark launches
- G4 GitOps in one line (Argo CD, Flux)
- G5 Environments: dev, stage, prod; config per environment; promotion
- J1 Spring Boot on ECS, EKS or EC2: config and profiles
- J2 AWS SDK for Java v2: S3, SQS, DynamoDB clients
- J3 Spring Cloud AWS: SQS listener, S3, parameter store
- J4 Lambda with Java: cold starts, SnapStart, package size
- J5 Connection pools and RDS Proxy: Hikari size vs database max connections
- J6 Graceful shutdown and health checks behind a load balancer
- J7 Testing with Testcontainers and LocalStack
- J8 Config and secrets in Spring: Secrets Manager, Parameter Store
- J9 JVM tuning in containers and GC choice
- A1 What Ansible is: agentless, inventory, ad-hoc command
- A2 Playbook shape: hosts, become, tasks, modules
- A3 Idempotency: why running twice is safe

