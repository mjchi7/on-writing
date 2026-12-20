For most new high-traffic APIs on Java 21, I'd use Spring MVC with virtual threads. You get the same ability to handle many concurrent I/O-bound requests, and you keep plain blocking code that is easier to write, debug, and hire for. Choose WebFlux when the API streams data over long-lived connections, or when you need backpressure between services.

There is one real catch on Java 21, called pinning, which I explain below. Check for it before you commit.

## What each option does

Both options solve the same problem. A classic Spring MVC server uses one platform thread per request. A platform thread is a normal operating-system thread, and each one costs about 1 MB of stack memory. So a server with a pool of 200 threads can work on only 200 requests at a time. When those requests wait on a database or another service, the threads sit idle.

WebFlux solves this with non-blocking I/O. A small number of event-loop threads, usually one per CPU core, handle all requests. Your code never waits for I/O. Instead, it returns a `Mono` or `Flux`, which are Reactor types that describe work to run when the data arrives.

Virtual threads solve it in the JVM. A virtual thread is a lightweight thread that the JVM manages. When it blocks on I/O, the JVM moves it off the operating-system thread, and that thread runs other work. You can have hundreds of thousands of virtual threads, so one thread per request is cheap again. Your code stays blocking and simple.

## Comparison

| | Spring MVC with virtual threads | Spring WebFlux |
|---|---|---|
| Code style | Normal blocking code | Reactive chains of `Mono` and `Flux` |
| Database access | JDBC, JPA, Hibernate | R2DBC or another reactive driver |
| HTTP client | `RestClient` or any blocking client | `WebClient` |
| Stack traces | Normal and readable | Hard to read, because the steps run on different threads |
| Learning cost | Low for most Java developers | High, and mistakes are easy to make |
| Streaming and backpressure | Possible, but you write it yourself | Built in |
| Risk of a hidden blocking call | Low | High: one blocking call stalls an event-loop thread and all requests on it |
| Java 21 caveat | Pinning (see below) | None |

## How to turn on virtual threads

In Spring Boot 3.2 or later, add one property:

```properties
spring.threads.virtual.enabled=true
```

Then Tomcat runs each request on its own virtual thread. A normal controller works without changes:

```java
@GetMapping("/orders/{id}")
public OrderDto getOrder(@PathVariable long id) {
    Order order = orderRepository.findById(id).orElseThrow();   // blocking JDBC call
    Customer customer = customerClient.get(order.customerId()); // blocking HTTP call
    return OrderDto.from(order, customer);
}
```

## Things to check on Java 21

Pinning. In Java 21, a virtual thread that blocks inside a `synchronized` block or method stays attached to its operating-system thread. This is called pinning. The JVM has only a few of these carrier threads, usually one per CPU core. If many requests pin at the same time, throughput drops sharply. Some older JDBC drivers, connection pools, and caching libraries use `synchronized` around I/O.

- Run your load tests with `-Djdk.tracePinnedThreads=full` to print a stack trace each time a thread pins.
- Upgrade the libraries that pin. Many popular libraries replaced `synchronized` with `ReentrantLock` for this reason.
- If you can use Java 24 or later, pinning on `synchronized` is fixed (JEP 491). Java 25 is the next long-term support release after 21, so plan to move to it.

Limits on downstream resources. Virtual threads let you accept many more concurrent requests. But your database pool still has a fixed number of connections, for example 50. If 10,000 requests arrive, 9,950 of them wait for a connection. Set timeouts on the pool, and limit concurrency to slow services, for example with a `Semaphore`.

`ThreadLocal` values. Each virtual thread has its own copy. With 100,000 threads, a large `ThreadLocal` cache uses a lot of memory. Keep `ThreadLocal` values small.

CPU-bound work. Virtual threads help only when requests wait on I/O. If each request spends most of its time on CPU work, neither option increases throughput. You need more CPU cores.

## When WebFlux is the better choice

- The API holds many long-lived connections, such as Server-Sent Events or WebSockets, and pushes data over them.
- A slow client or service must be able to make the sender send less data. Reactor supports this backpressure throughout the chain.
- You compose many async calls with timeouts, retries, and fallbacks, and your team already knows Reactor well.
- The rest of your stack is already reactive. For example, you use Spring Cloud Gateway, which runs on WebFlux.

If none of these apply, start with virtual threads. Before launch, run a load test that matches your expected traffic and watch for pinning, connection-pool waits, and latency at the 99th percentile.
