# Slot 2 Stats

Levels: Cold (right without hints), Shaky (partly or with hints), Failed (0 or explained). Write IDs with the day, for example TUE-J3, CORE-K4, MON-NODE-2, TUE-SQL-J2, TUE-STR-K1 or THU-SEC-J3.

## Passes per app and theme

|App|Mon OS|Tue DB|Wed Net|Thu Sec/API|Fri MQ|
|---|---|---|---|---|---|
|Uber|0|1|0|0|1|
|Flipkart|0|0|0|0|1|
|Netflix|1|0|0|0|0|
|Stripe|1|0|0|0|0|
|WhatsApp|0|0|0|0|0|
|Instagram|0|0|0|0|0|

Core questions asked: 0 (Mon Q2-Q4, Wed, Fri) Node quizzes done: 0 (NODE-1 to NODE-5) Tue SQL and streams passes: 0 Thu Java security passes: 0

## Checkpoints

- Cold: FRI-K2, MON-K2
- Shaky: TUE-K1, TUE-K2, TUE-J3, MON-J1, FRI-K1, FRI-J1, FRI-J2, FRI-K3, FRI-K4, MON-K1, MON-K3, MON-K5, MON-J7
- Failed: TUE-J4, FRI-G1, FRI-J3, MON-J2, MON-G1

## Weak list

- DB, ACID (TUE-K1): atomicity = all or nothing; isolation = no half-done work visible; durability = survives a crash.
- DB, transaction code (TUE-J3): load the entity by id (`this` is the service); checked exceptions don't roll back by default.
- DB, isolation (TUE-K2): dirty read; Read Uncommitted, Read Committed, Repeatable Read, Serializable.
- DB, locking (TUE-J4): `@Lock(PESSIMISTIC_WRITE)` or `@Version`; a Java lock doesn't protect across servers and releases before commit.
- Spring Kafka API details: `topics=` (not `topic`), `Acknowledgment` type, `ack.acknowledge()`, no annotation on a producer, `log.info` not `log.success`.
- Producer send is async: result comes in the callback (`whenComplete`), not try/catch. Key (tripId) = same partition = ordered per trip.
- Producer config: `acks: all`, retries, `enable.idempotence`, serializers (FRI-G1, shown).
- Ordering: Kafka orders only within a partition; key = orderId, not the person; no key breaks ordering, not load.
- Consumer groups: offset is per partition per group in `__consumer_offsets`; rebalance pauses the group, then resumes from the last committed offset; lag = latest minus committed.
- Idempotent consumer: id plus unique constraint, check and save in one transaction (FRI-J3, shown).
- Kafka vs Solace/AMQ: same group = queue behaviour, different groups = topic behaviour.
- OS, process vs thread (MON-K1): a process has its own memory, threads in one process share the heap. A context switch saves and restores registers, program counter and stack pointer. The bigger cost is cold CPU caches. Switching between processes is worse.
- OS, `start()` vs `run()` (MON-J1): `run()` is a normal call on the calling thread, `start()` creates a new thread and can be called only once. `Thread t = new Thread(task, "name"); t.start();`.
- OS, `@Async` setup (MON-G1): `@EnableAsync`, a `ThreadPoolTaskExecutor` bean (core, max, bounded queue, name prefix, `initialize()`), `@Async("beanName")` on a service method. No `@EnableAsync` means silently ignored, and a call from the same class skips the proxy.
- OS, thread states (MON-K3): six states: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED. Ready and running are both RUNNABLE. Blocking on DB IO still shows RUNNABLE, waiting for a `synchronized` lock is BLOCKED.
- OS, executor shutdown (MON-J2): `Executors.newFixedThreadPool(n)`, `submit(...)`, then `shutdown()`, `awaitTermination(10, TimeUnit.SECONDS)`, and `shutdownNow()` if it returns false. There is no `ThreadPool` class.
- OS, race condition (MON-K5): `balance = balance + 100` is read, add, write, so two threads can both write 100. Final value is 100 or 200. `volatile` does not fix it, because it gives visibility but not atomicity.
- OS, thread-safe counter (MON-J7): `public synchronized void increment()` (modifier before the return type), and `get()` must be `synchronized` too. Or `AtomicInteger.incrementAndGet()`. Two methods with the same signature can't share one class.
- OS, not yet asked: K6 volatile, synchronized and happens-before (ask first next Monday).

## Strong list (Cold, check again after a few weeks)

- FRI-K2 Delivery semantics (MQ).
- MON-K2 CPU-bound vs IO-bound: CPU-bound pool is about the number of cores (8 cores, 8 threads); IO-bound pools can be bigger because waiting threads don't use a core, limited by what the downstream allows and by memory per thread; `newCachedThreadPool` has no cap, so a spike can run out of memory; the rough formula is cores × (1 + wait time / compute time).

## Session log (date, theme, IDs asked, passes, time)

- 2026-12-18 (Fri), MQ, Uber: K1, J1, K2, J2. Flipkart: K3, G1, K4, J3. Passes: 2 (stopped by choice, tired after Slot 1). Time: add your own.
- 2026-12-21 (Mon), OS, Netflix: K1, J1, K2, G1. Stripe: K3, J2, K5, J7. Passes: 2 (stopped by choice, tired after Slot 1 DSA). Time: add your own. Not recorded: WhatsApp pass 3 Q1 (K6) was asked but not answered; ask it first next Monday.
- 2026-12-22 (Tue), DB, Uber: K1, J3, K2, J4. Warm-up: MON-J1, listener ack (needed the answer). Passes: 1 (tired). Extra pass not done.