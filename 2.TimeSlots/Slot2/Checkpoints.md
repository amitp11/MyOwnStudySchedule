# Slot 2 Checkpoints

K = concept, J = code, G = config. Extra pass items (Mon Node, Tue SQL and streams, Thu Java security) have their own IDs at the end.

## MON: OS

- K1 Process vs thread, context switch
- K2 CPU-bound vs IO-bound, pool sizing
- K3 Thread states and lifecycle
- K4 Platform vs virtual threads
- K5 Race condition and atomicity
- K6 volatile, synchronized, happens-before
- K7 Deadlock, livelock, starvation
- K8 Locks: ReentrantLock, ReadWriteLock
- K9 Concurrent collections
- K10 ThreadLocal and its risks
- J1 Thread and Runnable, run vs start
- J2 ExecutorService and shutdown
- J3 Callable and Future
- J4 CompletableFuture chaining and allOf
- J5 CountDownLatch and Semaphore
- J6 Producer-consumer with BlockingQueue
- J7 Thread-safe counter and cache
- J8 Scheduled task
- G1 ThreadPoolTaskExecutor and @Async
- G2 @Scheduled and scheduler pool
- G3 Graceful shutdown

## TUE: DB

- K1 ACID
- K2 Isolation levels and anomalies
- K3 Index types and when unused
- K4 Query plan and slow queries
- K5 Normalization vs denormalization
- K6 Optimistic vs pessimistic locking
- K7 Replication and sharding
- K8 SQL vs NoSQL
- K9 Caching strategies and invalidation
- K10 Transaction propagation and proxies
- J1 Entity and relationships
- J2 Repository and @Query
- J3 @Transactional rollback and TransactionTemplate
- J4 @Version and lock queries
- J5 Fix N+1 (fetch join, entity graph)
- J6 Pagination and projections
- J7 SQL: joins, group by, window functions
- J8 @Cacheable and @CacheEvict
- G1 Datasource, JPA and Hikari
- G2 Multiple databases in one Spring Boot app
- G3 Redis
- G4 Flyway

## WED: Networking

- K1 DNS, TCP, TLS request journey
- K2 HTTP/1.1, HTTP/2, HTTP/3
- K3 Methods, status codes, idempotency
- K4 L4 vs L7 load balancing and CDN
- K5 WebSocket, SSE, long polling
- K6 REST vs gRPC vs GraphQL
- K7 Timeouts and connection pooling
- K8 Retry, backoff, jitter
- K9 Circuit breaker and bulkhead
- K10 Rate limiting algorithms
- J1 REST controller with validation
- J2 @ControllerAdvice error handling
- J3 RestClient, WebClient or Feign call
- J4 Retry, circuit breaker and fallback
- J5 Parallel calls with CompletableFuture
- J6 Idempotency-key handling
- J7 Filter or interceptor
- G1 Client timeouts and connection pool
- G2 Resilience4j
- G3 Server threads, compression, shutdown

## THU: Security, API, React

- K1 Authentication vs authorization
- K2 JWT vs session
- K3 OAuth2 and OIDC flows
- K4 XSS, CSRF, CORS
- K5 Hashing vs encryption, password storage
- K6 SQL injection and input validation
- K7 API versioning and design
- K8 Spring Security filter chain
- K9 React state, props, re-render
- K10 React hooks, context, lifting state
- J1 SecurityFilterChain
- J2 JWT filter
- J3 Role checks with @PreAuthorize
- J4 Password encoding and user details
- J5 React component with useState
- J6 useEffect API call with loading, error, auth header
- J7 Refresh token on 401 and retry once
- G1 CORS
- G2 JWT / OAuth2 resource server
- G3 Profiles and secrets

## FRI: MQ

- K1 Queue vs topic
- K2 Delivery semantics
- K3 Kafka partitions and ordering
- K4 Consumer groups, offsets, rebalance, lag
- K5 Replication, ISR, acks
- K6 Idempotent producer and transactions
- K7 Retry, DLQ, poison message
- K8 Outbox pattern
- K9 Saga
- K10 Kafka vs RabbitMQ
- J1 KafkaTemplate send with callback
- J2 @KafkaListener with manual ack
- J3 Idempotent consumer
- J4 Retry and dead-letter topic
- J5 RabbitMQ producer and listener
- J6 Outbox publisher
- G1 Kafka producer
- G2 Kafka consumer
- G3 RabbitMQ
- G4 Error handler and DLT

## EXTRA PASS (Mon Q2-Q4, Wed, Fri): Core Java and Spring

Concepts:

- K1 OOP and SOLID
- K2 equals and hashCode
- K3 Immutability and String pool
- K4 HashMap internals
- K5 List, Set, Map choices
- K6 Generics and wildcards
- K7 Checked vs unchecked exceptions
- K8 JVM memory areas
- K9 Garbage collection and memory leaks
- K10 Class loading
- K11 Java 8 to 21 features
- K12 IoC, DI and bean scopes
- K13 Bean lifecycle
- K14 AOP and proxies
- K15 Spring Boot auto-configuration
- K16 Microservice patterns
- K17 Unit vs integration testing Code:
- J1 Stream grouping and sorting
- J2 Stream reduce and flatMap
- J3 Comparator and Comparable
- J4 Optional
- J5 Immutable class
- J6 Singleton
- J7 Builder, Factory, Strategy
- J8 Observer and Decorator
- J9 Custom exception and try-with-resources
- J10 Records, sealed types, switch patterns
- J11 LRU cache
- J12 Custom annotation with AOP
- J13 JUnit and Mockito
- J14 @SpringBootTest, MockMvc, Testcontainers
- G1 @ConfigurationProperties and profiles
- G2 Logging
- G3 Actuator

## MON EXTRA PASS: Node.js (understanding only; I show the code, you never write it; one Node quiz per Monday)

- NODE-1 Event loop and single thread vs Java thread-per-request
- NODE-2 Order of execution: sync code, microtasks (promises), timers, I/O
- NODE-3 CPU-bound work blocks Node: worker_threads and cluster vs Java ExecutorService
- NODE-4 libuv thread pool: why Node is not purely single-threaded
- NODE-5 async/await vs CompletableFuture, and Node vs Java virtual threads or WebFlux

## TUE EXTRA PASS: SQL and streams

SQL concepts:

- SQL-K1 Join types and where rows disappear (inner, left, anti-join, self-join)
- SQL-K2 WHERE vs HAVING, GROUP BY rules, NULL behaviour
- SQL-K3 Window functions: ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD
- SQL-K4 CTE vs subquery, EXISTS vs IN SQL code:
- SQL-J1 Top N per group
- SQL-J2 Second or Nth highest value
- SQL-J3 Find and delete duplicates
- SQL-J4 Running total and difference from the previous row
- SQL-J5 Customers with no orders (anti-join)
- SQL-J6 Three-table join with group by and having Streams concepts:
- STR-K1 Lazy evaluation, intermediate vs terminal, a stream is used once
- STR-K2 map vs flatMap, short-circuit operations
- STR-K3 Collectors: groupingBy with downstream, toMap duplicate keys, partitioningBy
- STR-K4 Parallel streams: when not to use, shared state, common pool Streams code:
- STR-J1 groupingBy with counting, then sort the result by value
- STR-J2 flatMap and distinct
- STR-J3 toMap with a merge function and LinkedHashMap
- STR-J4 reduce, summarizingInt, IntStream, joining
- STR-J5 Top N or second highest with streams
- STR-J6 Convert a for-loop to a stream, and spot where a stream is the wrong tool

## THU EXTRA PASS: Java security

Concepts:

- SEC-K1 Hashing vs HMAC vs encryption; why MD5 and SHA-1 are out
- SEC-K2 Password storage in Java: BCrypt or Argon2, salt, cost factor
- SEC-K3 Symmetric vs asymmetric (AES-GCM, RSA), signatures, JWT HS256 vs RS256, key rotation
- SEC-K4 SecureRandom vs Random
- SEC-K5 TLS and mTLS in Java: keystore vs truststore, certificate expiry, handshake errors
- SEC-K6 Common Java vulnerabilities: SQL injection, SSRF, XXE, path traversal
- SEC-K7 Insecure deserialization: ObjectInputStream, Jackson default typing
- SEC-K8 Secrets and dependencies: no secrets in code or logs, Vault or Key Vault, Log4Shell, dependency scanning Code:
- SEC-J1 Fix a vulnerable JDBC or JPA query (PreparedStatement, named parameters)
- SEC-J2 BCryptPasswordEncoder encode and matches
- SEC-J3 HMAC-SHA256 webhook signature check with constant-time compare
- SEC-J4 AES-GCM encrypt and decrypt (random IV, tag)
- SEC-J5 SecureRandom token with expiry
- SEC-J6 Fix code that deserializes untrusted input or parses XML unsafely
- SEC-J7 Config: server.ssl properties and a RestClient with a custom truststore