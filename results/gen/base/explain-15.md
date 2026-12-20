**Backpressure** is a mechanism that lets a slow consumer in a streaming system signal upstream producers to slow down, so data isn't produced faster than it can be processed.

## The problem it solves

In any pipeline, stages run at different speeds. Say a producer emits 10,000 events per second, but the downstream consumer (maybe it writes to a database) can only handle 2,000 per second. The extra 8,000 events per second have to go *somewhere*. Without backpressure, they pile up in buffers between the stages.

Backpressure is the feedback loop that flows the opposite direction from the data: the consumer says "I'm full, wait," and the producer responds by pausing, slowing down, or otherwise adjusting.

## How it's typically implemented

- **Bounded buffers / blocking queues:** The queue between stages has a fixed size. When it's full, the producer's write blocks until there's room. Simple and very common (e.g., Go channels, Java's `BlockingQueue`).
- **Pull-based / demand signaling:** The consumer explicitly requests *n* items, and the producer sends no more than that. This is the model in Reactive Streams (`request(n)`), used by RxJava, Project Reactor, and Akka Streams.
- **Credit-based flow control:** The receiver grants "credits" to the sender, and each message spends one. Apache Flink uses this between tasks, and it's similar to how HTTP/2 and TCP flow-control windows work.
- **TCP itself:** The receive window naturally slows a sender when the receiver's buffer fills, which is why a slow reader on a socket eventually stalls the writer.
- **Consumer-controlled reads:** In systems like Kafka, consumers pull at their own pace, so the broker acts as a large durable buffer and backpressure shows up as growing consumer lag rather than a blocked producer.

## What happens if you ignore it

1. **Unbounded memory growth.** Buffers grow without limit until the process runs out of memory and crashes (OOM). This is the most common failure.
2. **Rising latency.** Even before a crash, each item waits longer and longer in the queue. Data that was "real-time" becomes minutes or hours stale.
3. **GC pressure and degraded throughput.** In managed runtimes, huge in-memory queues cause long garbage-collection pauses, which slows the consumer further and makes the backlog worse, a vicious cycle.
4. **Data loss.** If buffers are capped but there's no signal upstream, the system has to drop messages, often silently.
5. **Cascading failures.** A slow downstream service gets overwhelmed, times out, and triggers retries, which add even more load. One slow component can take down the whole pipeline.
6. **Unpredictable behavior.** The system may look fine under normal load and then fall over during a traffic spike, making the problem hard to reproduce.

## Alternatives when you can't slow the source

Sometimes the producer can't be told to slow down. Sensor data, user clicks, and market feeds keep arriving regardless. In those cases you choose an explicit strategy instead:

- **Buffer** to a durable store (e.g., Kafka) and catch up later.
- **Drop** data deliberately (drop oldest, drop newest).
- **Sample or aggregate** (keep every 10th event, or emit per-second summaries).
- **Scale out** consumers to raise processing capacity.
- **Load-shed** by rejecting requests with an error (e.g., HTTP 429 / 503) so clients back off.

The key point is that *some* decision gets made either way. Backpressure makes it deliberate and controlled; ignoring it means the decision is made for you, usually by an out-of-memory crash.
