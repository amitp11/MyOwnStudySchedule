# Checkpoints B: writing (code and interfaces)

## Threads (7)

- OS-J1 Thread and Runnable, run vs start
- OS-J2 ExecutorService and shutdown (includes OS-J3, Callable and Future)
- OS-J4 CompletableFuture chaining and allOf (includes NET-J5, parallel calls)
- OS-J5 CountDownLatch and Semaphore
- OS-J6 Producer-consumer with BlockingQueue
- OS-J7 Thread-safe counter and cache
- OS-J8 Scheduled task

## Database (7)

- DB-J1 Entity and relationships
- DB-J2 Repository and @Query
- DB-J3 @Transactional rollback and TransactionTemplate
- DB-J4 @Version and lock queries
- DB-J5 Fix N+1 (fetch join, entity graph)
- DB-J6 Pagination and projections
- DB-J8 @Cacheable and @CacheEvict

## Networking (6)

- NET-J1 REST controller with validation
- NET-J2 @ControllerAdvice error handling
- NET-J3 RestClient, WebClient or Feign call
- NET-J4 Retry, circuit breaker and fallback
- NET-J6 Idempotency-key handling
- NET-J7 Filter or interceptor

## Security (10)

- AUTH-J1 SecurityFilterChain
- AUTH-J2 JWT filter
- AUTH-J3 Role checks with @PreAuthorize
- AUTH-J4 UserDetailsService
- SEC-J1 Fix a vulnerable JDBC or JPA query (PreparedStatement, named parameters)
- SEC-J2 BCryptPasswordEncoder encode and matches
- SEC-J3 HMAC-SHA256 webhook signature check with constant-time compare
- SEC-J4 AES-GCM encrypt and decrypt (random IV, tag)
- SEC-J5 SecureRandom token with expiry
- SEC-J6 Fix code that deserializes untrusted input or parses XML unsafely

## Messaging (6)

- MQ-J1 KafkaTemplate send with callback
- MQ-J2 @KafkaListener with manual ack
- MQ-J3 Idempotent consumer
- MQ-J4 Retry and dead-letter topic
- MQ-J5 RabbitMQ producer and listener
- MQ-J6 Outbox publisher

## Core Java and Spring (10)

- CORE-J3 Comparator and Comparable
- CORE-J4 Optional
- CORE-J5 Immutable class
- CORE-J6 Singleton
- CORE-J9 Custom exception and try-with-resources
- CORE-J10 Records, sealed types, switch patterns
- CORE-J11 LRU cache
- CORE-J12 Custom annotation with AOP
- CORE-J13 JUnit and Mockito
- CORE-J14 @SpringBootTest, MockMvc, Testcontainers

## SQL and streams (12)

- SQL-J1 Top N per group (includes DB-J7 window functions)
- SQL-J2 Second or Nth highest value
- SQL-J3 Find and delete duplicates
- SQL-J4 Running total and difference from the previous row
- SQL-J5 Customers with no orders (anti-join)
- SQL-J6 Three-table join with group by and having (includes DB-J7 joins and group by)
- STR-J1 groupingBy with counting, then sort the result by value (includes CORE-J1, grouping and sorting)
- STR-J2 flatMap and distinct (includes CORE-J2 flatMap)
- STR-J3 toMap with a merge function and LinkedHashMap
- STR-J4 reduce, summarizingInt, IntStream, joining (includes CORE-J2 reduce)
- STR-J5 Top N or second highest with streams
- STR-J6 Convert a for-loop to a stream, and spot where a stream is the wrong tool

## LLD (Low-Level Design) interfaces; table design of the same module goes to C item 9 (12)

- LLD-1 Uber: trip state machine
- LLD-2 Uber: fare pricing (Strategy pattern)
- LLD-3 Flipkart: cart and order (Builder, Factory)
- LLD-4 Flipkart: inventory reservation
- LLD-5 Netflix: playback session
- LLD-6 Stripe: payment and idempotency
- LLD-7 Stripe: ledger
- LLD-8 Stripe: webhook delivery (Observer, Decorator)
- LLD-9 WhatsApp: message delivery and receipts
- LLD-10 WhatsApp: presence
- LLD-11 Instagram: news feed
- LLD-12 Instagram: likes and counters

## React, added only when I say (5)

- REACT-1 State, props and re-render
- REACT-2 Hooks: useState and useEffect
- REACT-3 Context and lifting state up
- REACT-4 API call with loading, error and auth header
- REACT-5 Refresh token on 401 and retry once

