# Slot 3 Stats (cloud track)

Levels: Strong or Weak (rules in Prompt.md). IDs are from Checkpoints.md (141 topics, 77 of them CORE). Claude returns the changed lines at the end of every session; I overwrite them here.

## Pass and next session

- Current pass: 1 of 3 (basics, same 14-question shape in every pass)
- Next app: Netflix (open with the 15-minute recall of Flipkart)
- Sessions done in the new format: 1
- Core topics touched: 18 of 77. All topics touched: 23 of 141.

## Apps

|Order|App|Pass 1|Pass 2|Pass 3|LLD modules done|Last date|
|---|---|---|---|---|---|---|
|1|Uber|5% (old format: Q1 HLD only, 2026-12-18)|||||
|2|Flipkart|71% (Q1-Q10 of 14, score 14/20)|||||
|3|Netflix|not done|||||
|4|Stripe|not done|||||
|5|WhatsApp|not done|||||
|6|Instagram|not done|||||

## Strong list (ID: level passed, session last asked; used for the recall block)

- H3: L1, old format, 2026-12-18
- W4 idempotency key (Uber recall): L1, session 1
- C8, C16, N5 (CloudFront, WAF rate rule): L1, session 1
- P1, P2 (GitHub Actions): L1, session 1
- C5, DB6 (cache warm-up and update): L1, session 1
- C20, DB8 (OpenSearch, change data capture): L1, session 1

## Weak list (ID: what went wrong; asked first in its slot)

- Flipkart Q1: average and peak requests per second; name overselling; say the flow (reserve, pay, confirm, notify)
- C1, C2, R9: ECS Fargate also runs 24/7; scale pods with HPA; pre-scale before the sale
- C3, C4, DB1: DynamoDB (database) is not a read replica (copy of RDS)
- LLD tables: orders, order_items, inventory, payments; guard stock with available_qty >= 1
- LLD interfaces: Strategy (not Interface Segregation); add InventoryService; no {} in interface methods
- Uber recall: reserve driver at offer time with a timeout; driver and rider tables and trip states; why not SQL for location writes
- H1, H2, H4, H5, H7: asked in the old format, answered partly or with hints
- Uber: use exact terms (geohash/H3, Redis replica and failover, state machine), not "geocodes" or "sharding and replica"
- Uber: do the QPS calculation (drivers online / 4 seconds, about 250k location updates per second) and use daily active users, not total users
- Uber: say reject and timeout in the ride flow; matching must reserve (lock) a driver so he is not offered twice
- Uber: non-functional requirements are latency, availability, no double assignment, no double charge (not "sharding and replica")
- Uber: payments need an idempotency key and a ledger (ACID reason for SQL, not only "business impact")
- Uber: a hot city (Delhi-type): partition per city or geo cell, surge pricing, timeout instead of waiting forever

## Slot gear (used from Pass 3 only; set every slot to 3 when Pass 3 starts, then 3 to 4; rules in Prompt.md)

|Slot|Level|Last two scores|
|---|---|---|
|Q1 Requirements and numbers|-||
|Q2 Edge and entry|-||
|Q3 Compute and scaling|-||
|Q4 Hands-on: build and ship|-||
|Q5 Data store and data model|-||
|Q7 Cache|-||
|Q8 Async and events|-||
|Q9 The app's special part|-||
|Q11 Network and security|-||
|Q12 Failures, scale and cost|-||
|Q13 Observability and SLOs|-||
|Q14 Hands-on: run and operate|-||

## Not asked yet

- Everything else in Checkpoints.md (H6, C, DB, N, L, B, A, P, G, D, T, S, O, R, SEC, J, W)
- IDs added during sessions: none yet

## Slips log (logged, not re-asked in Pass 1; fixed from Pass 2)

- SQS has no consumer groups; for fan-out use SNS to one SQS queue per service (Kafka consumer groups differ)
- java-version was 21 (v4 is the action version); mvn package does not run install

## LLD modules (module: result, session)

- Flipkart inventory reservation: tables 1/2, interfaces 1/2, session 1

## Hands-on areas asked (count per area; Q4 and Q14 rotate)

|Area|Times asked|Last pass level|Notes|
|---|---|---|---|
|Linux (L)|0|||
|Shell (B)|0|||
|Ansible (A)|0|||
|CI/CD and Git (P, G)|1|L1|read a GitHub Actions build|
|Docker and Kubernetes (D)|0|||
|Terraform, CLI, IAM (T, S)|0|||
|Observability (O)|0|||
|Reliability and SRE (R)|0|||
|Security on AWS (SEC)|0|||
|Networking (N)|0|||
|Java and Spring on AWS (J)|0|||
|Data on AWS (DB)|0|||
|Architecture (W)|0|||

## AWS services touched (name only when asked or taught)

- ElastiCache, RDS, DynamoDB, CloudFront, WAF, ALB, API Gateway, EC2 Auto Scaling, ECS Fargate, EKS, Lambda, SQS, SNS, MSK, OpenSearch, DMS (Kinesis named in Uber table)

## Warm refresher for next session (config, commands, Ansible, YAML)

- GitHub Actions: on: push; jobs; runs-on: ubuntu-latest; steps: checkout, setup-java 21, run: mvn -B package
- SQL: UPDATE inventory SET available_qty = available_qty - 1 WHERE product_id = ? AND available_qty >= 1;
- Flipkart Q11 (network and security) was shown but not answered; Q11-Q14 come first in Pass 2

## Session log (date, app, pass, questions asked of 14, time taken)

- 2026-12-18 (old format), Uber, Q1 HLD only: requirements and scale (1), components (1), request flow (1), data stores (2), failures and scaling (1) = 6 of 10. Q2 to Q4 not asked. Time not recorded.
- 2026-12-21, Flipkart, Pass 1, 10 of 14 (Q11 shown, unanswered), time not recorded

## Labs done (only what I said I did)

- none yet

## Interview summaries given (one per session)

- Flipkart: CloudFront, WAF and a load balancer take the sale traffic. Order services run on EKS and are scaled up before the sale. Orders and stock sit in RDS Multi-AZ with a conditional update against overselling; the catalogue is in DynamoDB, cached in ElastiCache. After payment, SNS fans out to one SQS queue with a dead letter queue per service. Search runs on OpenSearch, kept fresh by change data capture.