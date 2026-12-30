# Stats: Slot 2 (quizzes, writing, cloud)

Step: 1 (A only, first sitting 12 quizzes). Levels: everything easy.
C items 9 (table design) and React: not opened yet.

## Progress

|Section|Asked at least once|Pool|
|---|---|---|
|A|0|170|
|B|0|70 (+5 React)|
|C|0|69|

## New results (ID: score, date)

- none yet

# Carried over from the archived Slot 2 and Slot 3

Scores below are old but real. Old IDs still match the Checkpoints. OS-J3, DB-J7, CORE-J1, CORE-J2, CORE-J7 and CORE-J8 are now merged into other items.

## Weak (ask first). Add a one-line hook to each new one

### Code and Java (old Slot 2)

- DB, ACID (DB-K1): atomicity = all or nothing; isolation = no half-done work visible; durability = survives a crash.
- DB, transaction code (DB-J3): load the entity by id (`this` is the service); checked exceptions don't roll back by default.
- DB, isolation (DB-K2): dirty read; Read Uncommitted, Read Committed, Repeatable Read, Serializable.
- DB, locking (DB-J4): `@Lock(PESSIMISTIC_WRITE)` or `@Version`; a Java lock doesn't protect across servers and releases before commit.
- Spring Kafka API details: `topics=` (not `topic`), `Acknowledgment` type, `ack.acknowledge()`, no annotation on a producer, `log.info` not `log.success`.
- Producer send is async: result comes in the callback (`whenComplete`), not try/catch. Key (tripId) = same partition = ordered per trip.
- Producer config: `acks: all`, retries, `enable.idempotence`, serializers (MQ-G1, shown).
- Ordering: Kafka orders only within a partition; key = orderId, not the person; no key breaks ordering, not load.
- Consumer groups: offset is per partition per group in `__consumer_offsets`; rebalance pauses the group, then resumes from the last committed offset; lag = latest minus committed.
- Idempotent consumer: id plus unique constraint, check and save in one transaction (MQ-J3, shown).
- Kafka vs Solace/AMQ: same group = queue behaviour, different groups = topic behaviour.
- OS, process vs thread (OS-K1): a process has its own memory, threads in one process share the heap. A context switch saves and restores registers, program counter and stack pointer. The bigger cost is cold CPU caches. Switching between processes is worse.
- OS, `start()` vs `run()` (OS-J1): `run()` is a normal call on the calling thread, `start()` creates a new thread and can be called only once. `Thread t = new Thread(task, "name"); t.start();`.
- OS, `@Async` setup (OS-G1): `@EnableAsync`, a `ThreadPoolTaskExecutor` bean (core, max, bounded queue, name prefix, `initialize()`), `@Async("beanName")` on a service method. No `@EnableAsync` means silently ignored, and a call from the same class skips the proxy.
- OS, thread states (OS-K3): six states: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED. Ready and running are both RUNNABLE. Blocking on DB IO still shows RUNNABLE, waiting for a `synchronized` lock is BLOCKED.
- OS, executor shutdown (OS-J2): `Executors.newFixedThreadPool(n)`, `submit(...)`, then `shutdown()`, `awaitTermination(10, TimeUnit.SECONDS)`, and `shutdownNow()` if it returns false. There is no `ThreadPool` class.
- OS, race condition (OS-K5): `balance = balance + 100` is read, add, write, so two threads can both write 100. Final value is 100 or 200. `volatile` does not fix it, because it gives visibility but not atomicity.
- OS, thread-safe counter (OS-J7): `public synchronized void increment()` (modifier before the return type), and `get()` must be `synchronized` too. Or `AtomicInteger.incrementAndGet()`. Two methods with the same signature can't share one class.
- OS, not yet asked: K6 volatile, synchronized and happens-before (ask early).
- Net (NET-K5): WebSocket is client to server, not person to person; SSE is one open one-way stream.
- Net (NET-J1, J6): POST data in `@RequestBody` with `@Valid`; `@RequestHeader("Idempotency-Key")`; unique constraint.
- Core (CORE-K2): `equals(Object)` returns boolean, `hashCode()` returns int; equal objects need equal hashes.
- Core (CORE-K3, J5): immutable keys; `List.copyOf` in the constructor; final class.
- Net (NET-K7, K8, G2): threads pile up without timeouts; backoff and jitter; `@Retry` and `@CircuitBreaker` config.
- Net (NET-K10): token bucket is not sliding window; return 429; Redis across servers.

Also Shaky: DB-K1, DB-K2, DB-J3, OS-J1, MQ-K1, MQ-J1, MQ-J2, MQ-K3, MQ-K4, OS-K1, OS-K3, OS-K5, OS-J7, NET-K5, NET-J1, NET-K3, NET-J6, CORE-K2, CORE-K3, CORE-J5, NET-K7, NET-K8, NET-G2, NET-K10
Also Failed: DB-J4, MQ-G1, MQ-J3, OS-J2, OS-G1, NET-TOKEN-BUCKET (skipped, solution shown)

### Cloud and design (old Slot 3)

- C3, C4, DB1 (recall 1/2, session 2): replica is a copy of RDS for reads; Multi-AZ is the standby; OpenSearch searches
- C8, C16, N5 (failed recall, session 2): CloudFront is the CDN, WAF rate-based rule sits on it
- LLD tables and interfaces (recall 1/2 each, session 2): list the 4 tables; InventoryService; method signatures
- H1, H2 (Netflix Q1): average = users x hours / 24; bandwidth = peak viewers x 5 Mbps; check subscription in the flow
- C8, N5 (Netflix Q2): ALB or API Gateway for Play; signed URL or signed cookie; private S3 with OAC
- J4 (Netflix Q3): containers for steady load; SnapStart or Provisioned Concurrency for Lambda
- D1 (Netflix Q4): only the last stage ships; it has a JRE, not a JDK
- Flipkart Q1: average and peak requests per second; name overselling; say the flow (reserve, pay, confirm, notify)
- Uber recall: reserve driver at offer time with a timeout; driver and rider tables and trip states; why not SQL for location writes
- H1, H2, H4, H5, H7: asked in the old format, answered partly or with hints
- Uber: use exact terms (geohash/H3, Redis replica and failover, state machine), not "geocodes" or "sharding and replica"
- Uber: do the QPS calculation (drivers online / 4 seconds, about 250k location updates per second) and use daily active users, not total users
- Uber: say reject and timeout in the ride flow; matching must reserve (lock) a driver so he is not offered twice
- Uber: non-functional requirements are latency, availability, no double assignment, no double charge (not "sharding and replica")
- Uber: payments need an idempotency key and a ledger (ACID reason for SQL, not only "business impact")
- Uber: a hot city (Delhi-type): partition per city or geo cell, surge pricing, timeout instead of waiting forever

## Strong (recall now and then, oldest first)

- MQ-K2 Delivery semantics (MQ).
- OS-K2 CPU-bound vs IO-bound: CPU-bound pool is about the number of cores (8 cores, 8 threads); IO-bound pools can be bigger because waiting threads don't use a core, limited by what the downstream allows and by memory per thread; `newCachedThreadPool` has no cap, so a spike can run out of memory; the rough formula is cores × (1 + wait time / compute time).

- C1, C2, R9 (Fargate runs all the time, pre-scale before a sale): L1, session 2
- H3: L1, old format, 2026-12-18
- W4 idempotency key (Uber recall): L1, session 1
- P1, P2 (GitHub Actions): L1, session 1
- C5, DB6 (cache warm-up and update): L1, session 1
- C20, DB8 (OpenSearch, change data capture): L1, session 1

## Slips

- SQS has no consumer groups; for fan-out use SNS to one SQS queue per service (Kafka consumer groups differ)
- java-version was 21 (v4 is the action version); mvn package does not run install

## LLD modules (module: result, app, date)

- Flipkart inventory reservation: tables 1/2, interfaces 1/2, session 1

## Warm refresher for Section C

- Dockerfile: FROM maven AS build, mvn -B package; FROM temurin JRE; COPY --from=build the jar; ENTRYPOINT java -jar
- GitHub Actions: on: push; jobs; runs-on: ubuntu-latest; steps: checkout, setup-java 21, run: mvn -B package
- SQL: UPDATE inventory SET available_qty = available_qty - 1 WHERE product_id = ? AND available_qty >= 1;
- Flipkart Q11 (network and security) was shown but not answered; Q11-Q14 come first in Pass 2

## Services touched

- ElastiCache, RDS, DynamoDB, CloudFront, WAF, ALB, API Gateway, EC2 Auto Scaling, ECS Fargate, EKS, Lambda, SQS, SNS, MSK, OpenSearch, DMS (Kinesis named in Uber table)

## Session log (date, app, round, A/B/C reached, time)

- none yet in this format

## Old history

Slot 3 Pass 1 in the old format: Uber 5%, Flipkart 71%, Netflix 29%.

- 2026-12-18, MQ, Uber: K1, J1, K2, J2. Flipkart: K3, G1, K4, J3. Passes: 2 (stopped by choice, tired after Slot 1). Time: add your own.
- 2026-12-21, OS, Netflix: K1, J1, K2, G1. Stripe: K3, J2, K5, J7. Passes: 2 (stopped by choice, tired after Slot 1 DSA). Time: add your own. Not recorded: WhatsApp pass 3 Q1 (K6) was asked but not answered; ask it early.
- 2026-12-22, DB, Uber: K1, J3, K2, J4. Warm-up: OS-J1, listener ack (needed the answer). Passes: 1 (tired). Extra pass not done.
- 2026-12-23, Net, WhatsApp: K5, J1, K3, J6. Extra: CORE-K2 (concept and code), K3, J5. Uber: K7/K8, G2, K10, token bucket (skipped). Passes: 2 + extra. Time: add your own.
