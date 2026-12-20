For most new high-traffic APIs on Java 21, I recommend virtual threads with Spring MVC (or another blocking framework). Virtual threads give you throughput close to WebFlux for typical I/O-bound workloads. Your code also stays simpler to write, read, debug, and test. Choose WebFlux when you need streaming, backpressure, or fine control over concurrency in many parallel calls.

## Why virtual threads fit most APIs

A typical API request waits on I/O. For example, it calls a database, then calls one or two other services, and then returns JSON. In the classic thread-per-request model, each waiting request holds an operating-system thread. A server can run only a few thousand of these threads, so the thread pool limits throughput.

WebFlux solves this problem with non-blocking I/O. A small number of threads handle many requests, because a request releases its thread while it waits. The cost is the programming model. You write the logic as chains of `Mono` and `Flux` operators, and every library in the call path must be non-blocking.

Virtual threads solve the same problem in the JVM. A virtual thread is a lightweight thread that the JVM manages. When a virtual thread blocks on I/O, the JVM unmounts it and uses the carrier OS thread for other work. You can run hundreds of thousands of virtual threads, so you can keep plain blocking code.

Here is the same handler in both styles:

```java
// Spring MVC on virtual threads
@GetMapping("/orders/{id}")
OrderView get(@PathVariable long id) {
    Order order = orderRepo.findById(id).orElseThrow();
    Customer customer = customerClient.get(order.customerId());
    return OrderView.of(order, customer);
}
```

```java
// WebFlux
@GetMapping("/orders/{id}")
Mono<OrderView> get(@PathVariable long id) {
    return orderRepo.findById(id)
        .switchIfEmpty(Mono.error(new NotFoundException()))
        .flatMap(order -> customerClient.get(order.customerId())
            .map(customer -> OrderView.of(order, customer)));
}
```

In Spring Boot 3.2 or later, you turn on virtual threads with one property:

```properties
spring.threads.virtual.enabled=true
```

## Comparison

| Point | Virtual threads + Spring MVC | Spring WebFlux |
|---|---|---|
| Throughput for I/O-bound requests | High, close to WebFlux in most benchmarks | High |
| Code style | Plain sequential code | Reactive operator chains |
| Stack traces and debugging | Normal stack traces | Hard to read without extra tools |
| Database access | JDBC, JPA, and existing drivers | Requires R2DBC or another reactive driver |
| Streaming and backpressure | Manual | Built in |
| Hiring and onboarding | Most Java developers already know the model | Requires reactive experience |
| Maturity | Final in Java 21 (2023), with some known issues | Stable since 2017 |

## When WebFlux is the better choice

- Your API streams data, for example with Server-Sent Events, WebSockets, or large responses that you send in chunks.
- You need backpressure, so that a slow consumer limits how fast a producer sends data.
- One request calls many services in parallel and combines the results with timeouts and fallbacks. Reactor operators handle this well. On Java 21, structured concurrency is still a preview feature.
- Your team already knows Reactor well and has a working reactive codebase.

## Caveats for virtual threads on Java 21

- **Pinning.** On Java 21, a virtual thread that blocks inside a `synchronized` block stays attached to its carrier thread. Some older libraries and JDBC drivers use `synchronized` around I/O. Under load, this pinning can reduce throughput a lot. Java 24 fixed most of this problem (JEP 491). On Java 21, replace `synchronized` with `ReentrantLock` in your own code. Also check your driver versions. You can detect pinning with the JVM flag `-Djdk.tracePinnedThreads=full`.
- **Limits on downstream resources.** Virtual threads remove the thread-pool limit, so your service can now send far more parallel calls to the database. Your connection pool then becomes the limit. Set the pool size on purpose, and use a semaphore or a rate limiter for slow downstream services.
- **ThreadLocal use.** Some libraries cache large objects in `ThreadLocal`. With one virtual thread per request, these caches are created again for each request, so memory use can grow.
- **CPU-bound work.** Neither option helps much when requests spend most of their time on computation. In that case, the number of CPU cores sets the limit.

Before you decide, run a load test with your real database and downstream calls. Measure throughput, p99 latency, and memory for both options. The results depend heavily on your drivers and your traffic pattern.
