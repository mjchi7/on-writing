Backpressure is a way for a slow part of a streaming system to tell the faster part before it to slow down. If you ignore it, data piles up between the two parts. Then the system runs out of memory and crashes, or it starts to lose data, or both.

## The problem it solves

A streaming system moves a continuous flow of records through several steps. A **producer** sends records, and a **consumer** processes them. The two often run at different speeds.

For example, a producer sends 10,000 events per second, but the consumer can process only 6,000 per second. Every second, 4,000 events wait in a buffer between them. If each event is 1 KB, the buffer grows by about 4 MB per second. A 1 GB in-memory buffer fills in about 4 minutes.

Backpressure gives the consumer a way to report its limit to the producer. The producer then sends at the rate the consumer can handle, or it stops until the consumer catches up.

## What happens if you ignore it

- Memory grows until the process crashes. An unbounded buffer keeps growing, so the consumer process eventually gets an out-of-memory error. When it restarts, it loses every event that was in the buffer.
- Latency increases. Each new event waits behind all the events already in the buffer. In the example above, after 4 minutes the buffer holds about 1 million events. A new event then waits about 3 minutes before the consumer processes it.
- Data is lost without notice. A bounded buffer stops the memory growth, but it must reject new events when it is full. If no one designed for this, those events are lost and no one sees an error.
- Other instances can fail too. A large buffer causes long garbage-collection pauses, so the consumer answers health checks slowly. Then a load balancer or orchestrator may restart it, and its load moves to other instances. Those instances can then fail in the same way.

## How systems apply backpressure

| Method | How it works | Example |
|---|---|---|
| Block the producer | The buffer has a size limit. The producer waits when the buffer is full. | TCP flow control, a bounded queue |
| Pull instead of push | The consumer asks for the next N records when it is ready. | Reactive Streams `request(n)`, Kafka consumers |
| Credit-based flow control | The consumer gives the producer a number of "credits", and each record uses one credit. | Apache Flink between tasks |
| Drop or sample | The system keeps some records and discards the rest on purpose. | Metrics and debug logs, where some loss is acceptable |
| Buffer on disk | Records wait on disk, which holds far more data than memory. | Kafka topics, where consumer lag grows |
| Reject at the edge | The entry point refuses new requests. | An API that returns HTTP 429 or 503 |

Here is a short Python example of the first method. The queue holds at most 100 items. When it is full, `await queue.put()` makes the producer wait until the consumer removes an item.

```python
import asyncio

async def producer(queue):
    for i in range(1000):
        await queue.put(i)  # waits here when the queue is full

async def consumer(queue):
    while True:
        item = await queue.get()
        await asyncio.sleep(0.01)  # slow processing
        queue.task_done()

async def main():
    queue = asyncio.Queue(maxsize=100)
    asyncio.create_task(consumer(queue))
    await producer(queue)
    await queue.join()

asyncio.run(main())
```

If you change `maxsize=100` to `maxsize=0`, the queue has no limit. Then the producer puts all 1,000 items into memory at once, with no backpressure.

## Things to watch for

- Backpressure moves the slowdown toward the source. At the first step of the system, something must still absorb the extra load. A sensor or a user cannot pause, so the first step must buffer, drop, or reject data. Decide which of these is correct for your data.
- Backpressure makes the whole pipeline run at the speed of its slowest step. If the consumer is always slower than the input, you need more consumer capacity, for example more consumer instances or more partitions.
- Monitor the queue depth or the consumer lag. A steady rise in either number shows that the consumer cannot keep up, before memory runs out.
