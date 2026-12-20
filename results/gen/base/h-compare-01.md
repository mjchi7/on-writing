For most new high-traffic APIs on Java 21+, I'd lean toward **virtual threads** (with Spring MVC or a similar blocking framework), unless you have specific needs that favor reactive programming.

## Why virtual threads are usually the better default

- **Simpler code.** You write ordinary blocking, imperative code. Stack traces are readable, debugging works normally, and `try/catch`, loops, and `ThreadLocal` behave as expected.
- **Comparable throughput for I/O-bound work.** The main reason people adopted WebFlux was to avoid tying up an OS thread per request while waiting on I/O. Virtual threads solve that same problem: a blocked virtual thread unmounts from its carrier thread, so you can have hundreds of thousands of concurrent requests in flight.
- **Easier hiring and onboarding.** Most Java developers know blocking-style code. Reactor's operators (`flatMap`, `switchIfEmpty`, backpressure, schedulers) have a real learning curve, and mistakes are easy to make and hard to spot.
- **Ecosystem compatibility.** You can use JDBC, JPA, and standard blocking client libraries directly. With WebFlux, you need reactive drivers (R2DBC, reactive Mongo, etc.) throughout, or you lose the benefits.
- **Easy to enable.** In Spring Boot 3.2+, it's one property: `spring.threads.virtual.enabled=true`.

## When WebFlux still makes sense

- **Streaming and backpressure.** If your API does server-sent events, WebSockets, or streams large data with flow control, Reactor's model fits naturally.
- **Complex async composition.** If a request fans out to many downstream calls and combines results with timeouts, retries, and fallbacks, reactive operators can express that compactly. (Structured concurrency is improving this for virtual threads, but it's still a preview feature in some versions.)
- **Existing reactive codebase or team expertise.** If your team already knows Reactor well and your stack is reactive end to end, there's little reason to switch.

## Caveats with virtual threads

- **Pinning.** In Java 21, a virtual thread that blocks inside a `synchronized` block or native call gets pinned to its carrier thread, which can reduce scalability. Java 24 (JEP 491) fixed the `synchronized` case. If you're on 21, prefer `ReentrantLock` in hot paths and check your libraries. You can detect pinning with `-Djdk.tracePinnedThreads=full` or JFR events.
- **Downstream limits don't disappear.** Virtual threads make it cheap to have many concurrent requests, but your database connection pool still has, say, 50 connections. You need to think about limits explicitly (semaphores, pool sizing, bulkheads), or you'll just move the bottleneck.
- **CPU-bound work doesn't benefit.** Virtual threads help with waiting, not computing.
- **Be careful with `ThreadLocal` caching.** Libraries that cache expensive objects per thread can behave badly when you have a million threads.

## My recommendation

Start with Spring MVC on virtual threads, preferably on Java 21 or later (ideally 24+ to avoid most pinning issues). Load test early with realistic traffic, watch for pinning and connection pool saturation, and only reach for WebFlux if you have a concrete streaming or backpressure requirement that the simpler model can't handle well.

If you share more about the workload (mostly DB calls? fan-out to other services? streaming?), I can give a more specific answer.
