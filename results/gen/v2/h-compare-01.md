For most new high-traffic APIs on Java 21, I recommend virtual threads with a standard blocking framework such as Spring MVC. They give you throughput close to WebFlux for typical I/O-bound workloads, and your code stays simpler to write, read, and debug. WebFlux is still a good choice in a few specific cases, which I list below.

## Why virtual threads fit most APIs

A typical API handler calls a database, calls other services, and returns a response. Most of the time, the thread waits for I/O. With classic platform threads, each waiting request holds an operating-system thread, so the server runs out of threads at a few thousand concurrent requests.

Virtual threads remove this limit. The JVM unmounts a virtual thread from its carrier thread when the virtual thread blocks on I/O. As a result, one server can hold hundreds of thousands of concurrent requests. You keep plain sequential code, normal stack traces, and normal `try`/`catch` error handling.

In Spring Boot 3.2 and later, you turn this on with one property:

```properties
spring.threads.virtual.enabled=true
```

Most existing libraries also work without changes. This includes JDBC drivers, `RestClient`, and Spring Data JPA.

## Caveats for virtual threads in Java 21

Java 21 has some limits that you should check before you commit:

- **Pinning.** In Java 21, a virtual thread that blocks inside a `synchronized` block stays attached to its carrier thread. If many requests do this at once, throughput drops. Some older JDBC drivers and libraries use `synchronized` around I/O. Java 24 removes most of this problem (JEP 491), so a newer JDK reduces the risk. On Java 21, you can find pinning with `-Djdk.tracePinnedThreads=full` or with JFR events.
- **Limited downstream resources.** Virtual threads let you accept more requests, but your database connection pool still has a fixed size. You need to limit concurrency to the database with the pool size or a semaphore. Otherwise, requests wait in the pool queue and time out.
- **ThreadLocal use.** Each virtual thread has its own ThreadLocal values. If a library caches large objects in ThreadLocals, memory use can grow with the number of requests.

## When WebFlux is the better choice

WebFlux uses a small number of event-loop threads and non-blocking I/O through Project Reactor. It makes sense in these cases:

- You need streaming features, such as server-sent events, WebSockets, or long-lived connections, with backpressure. Backpressure means that a slow consumer can tell a fast producer to send less data. Reactor supports this directly.
- Your team already knows Reactor well and has working WebFlux services.
- Your whole stack is already non-blocking. Examples are R2DBC for the database and the reactive drivers for MongoDB, Redis, or Cassandra.
- You need fine control over memory per connection at very high connection counts.

WebFlux has real costs. The code uses `Mono` and `Flux` chains, which are harder to read and debug. Stack traces often show Reactor internals and not your code. Also, one blocking call on an event-loop thread slows down every request on that thread.

## A practical way to decide

1. Start with Spring MVC and virtual threads, unless you have one of the WebFlux needs above.
2. Check that your JDBC driver and main libraries do not pin threads, or use Java 24 or later.
3. Load-test a realistic endpoint with your real database and downstream services. Measure latency at the 99th percentile, not only throughput.
4. Move to WebFlux only if the test shows a limit that virtual threads cannot solve.

If you tell me more about your traffic pattern, data stores, and team experience, I can give a more specific answer.
