# Genpact Prep Stats (v3, saved 15 Dec, paused during Set 2)
Interview: Wed 16 Dec 2026, reporting 11:00 AM-12:00 PM.
Venue: Pegasus Tower, 4th Floor, Sector 132, Noida. SPOC: Sittu Roy.
Old-format questions done: 32. Sets done (new format): 1 of 5. Set 2 in progress: Q1-Q3 done.
RESUME POINT: Set 2, Q4 (DevOps: webhook trigger, Dockerfile, faster Maven build), then Q5 (SQL+streams, easy).
Set format: Q1 concept, Q2 concept, Q3 coding (easy-medium, no hard), Q4 DevOps (deeper + explained), Q5 SQL+streams (easy).
After set 5: resume defence + HR + short mock.
Last time check: 5:10 PM (during Set 2 Q2).

## Old blocks (before the mails)
|Block|Topic|Status|Score|To revise|
|---|---|---|---|---|
|1|Project story|Done|1/2|Project name, stack, result; heap dump|
|2|Core Java|Done|1.5/2|GC roots, Eden/S0/S1, hashCode|
|3|JDK 8-21|In progress|1.3/2|Streams, virtual threads; Optional, records|
|4|Concurrency|In progress|2/2|CompletableFuture, synchronized|
|5|Spring Boot and MVC|In progress|1.7/2|Bean lifecycle, AOP, @Transactional|
|6|APIs, SOAP, OAuth|Done|1.3/2|Client credentials, idempotency key, WSDL|
|7|SQL Server|In progress|1.3/2|PARTITION BY, slow query, procedures|
|R|Resume defence|In progress|1.4/2|Solace: add own part; DLQ vs lost; Left: Kafka, design patterns|
|HR|Reason for change, gap since Sep, hybrid, 20 LPA|Not started|-|-|

## New sets
|Set|Q1 Concept|Q2 Concept|Q3 Coding|Q4 DevOps|Q5 SQL+Streams|Score|
|---|---|---|---|---|---|---|
|1|@Transactional: 1.3|(not in this set)|First non-repeating char: 1.5|CI/CD pipeline: 1.3|Top-2 per dept: 0.5|avg 1.15|
|2|Microservices retry/breaker/idempotency: 1.3|Bean lifecycle, AOP, DI: 1.1|Merge intervals: 0 (new to him) then Insert Interval retry: 0.5|NEXT: webhook, Dockerfile, Maven build speed|Max salary per dept + stream|so far 0.97|
|3|Concurrency + virtual threads|JVM, GC, memory leak|HashMap / sliding window (easy-medium)|Kubernetes: pods, deployment, probes, rolling update|Joins + filter/map|-|
|4|REST + OAuth/JWT + Spring Security|Kafka + DLQ|Multithreading snippet|Secrets, rollback, Azure to AWS mapping|HAVING + stream count|-|
|5|Saga, distributed design|Design patterns + SOLID, JUnit/Mockito|Singleton/Builder or easy-medium problem|Monitoring, logs, cloud-native design|groupingBy; top-N retry if time|-|

## Weak list
- Client credentials: auth server gives the token
- Failed message: retry limit then DLQ, don't swallow
- Slow query: find, plan, fix, verify
- Memory leak: confirm, heap dump, MAT
- Intro with real details
- Cloud: hands-on is Azure; AWS only as concept mapping
- Virtual threads (named twice in the JD)
- @Transactional: proxy, self-invocation skips it, rollback only on RuntimeException unless rollbackFor
- Top-N per group: PARTITION BY + DENSE_RANK in a subquery; streams groupingBy + collectingAndThen
- Pipeline builds an image from the repo Dockerfile; rollback = redeploy previous version (helm rollback)
- Webhook = HTTP POST with signed JSON payload to the CI/CD tool, which matches a trigger rule and starts the pipeline
- Failure story: no protection = threads pile up, cascading failure. Retry only transient errors, backoff + jitter. Breaker states: closed, open, half-open
- Idempotency key: created once by the caller, reused on retries, unique constraint, return the stored result
- Bean lifecycle: create, inject, @PostConstruct, ready, @PreDestroy; proxies are made by BeanPostProcessor
- AOP terms: aspect, advice, pointcut, join point; same self-invocation trap as @Transactional
- Constructor injection: final fields, fail early, easy tests; circular dependency fails at startup
- Intervals: sort by start, merge with max end; sorted input allows O(n) insert; sort means O(n log n)
- Java: getOrDefault, Character vs char, Integer compared with .equals(), Arrays.sort with lambda comparator

## Checklist
- [x] Confirmation mail sent
- [x] Venue and time known (mail received)
- [x] Updated resume sent to recruiter
- [ ] Resume printed (2-3 copies), Aadhaar or PAN ready
- [ ] Route and travel time checked, leave to reach by about 10:30
- [ ] Well dressed; only mobile phone, no laptop or other electronics
- [ ] Call recruiter at the security gate