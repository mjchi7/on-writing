Backpressure is the state when one part of a streaming system receives data faster than it can process it. The word also names the methods that let the slow part make the fast part send less data. If you ignore backpressure, the unprocessed data piles up. Then the system gets slower, uses more and more memory, and in the end it crashes or loses data.

## What a streaming system is

A streaming system processes data continuously as it arrives, in small pieces called events or records. Examples of events are clicks on a website, payments, or readings from a sensor.

The data passes through a chain of stages. A producer creates events. A consumer reads those events and does work with them, such as writing them to a database. One stage is often the consumer of the stage before it and the producer for the stage after it.

Between two stages there is usually a buffer. A buffer is a queue in memory or on disk that holds events after the producer sends them and before the consumer reads them.

## How the problem starts

Say that a producer sends 10,000 events per second. The consumer writes each event to a database and can only handle 8,000 events per second. Every second, 2,000 more events wait in the buffer.

If the buffer holds 1,000,000 events, it is full after 500 seconds, which is a little over 8 minutes. During those 8 minutes, each new event also waits longer before the consumer processes it. After one minute, a new event waits behind 120,000 others, so it is processed about 15 seconds after it arrives.

A short burst is usually fine, because the consumer clears the buffer when the producer slows down again. The problem is a gap that lasts, or a burst that is larger than the buffer.

## What happens if you ignore it

The result depends on the kind of buffer:

- If the buffer in memory has no size limit, the process uses more and more memory. Then the operating system or the runtime stops the process with an out-of-memory error. All the events that were in the buffer are lost.
- If the buffer has a size limit and the system drops events when it is full, the data is silently incomplete. For example, a dashboard shows fewer sales than really occurred.
- If the buffer is on disk, as in Kafka, the delay keeps growing. This delay is called consumer lag. Kafka also deletes old events after a set time, which is 7 days by default. A consumer that is more than 7 days behind never reads the deleted events.

Problems also spread to other parts of the system. A slow consumer can cause timeouts in the producer. Many producers then retry the request, which sends even more data to the stage that is already overloaded.

## How systems handle backpressure

1. Block the producer. The buffer has a fixed size, and when it is full, the producer waits until there is space. This keeps memory use fixed and loses no data. The cost is that the producer slows down too, so the slowdown moves to the stage before it.
2. Let the consumer ask for data. In a pull model, the consumer requests a fixed number of events when it is ready for them. The Reactive Streams standard for Java uses this method. A consumer calls `request(100)`, and the producer sends at most 100 events. Kafka consumers also pull events, so the broker never pushes more than a consumer asks for.
3. Drop or sample data on purpose. For data such as metrics, you can keep one reading in ten. This is acceptable only when the business can lose some events.
4. Add capacity. You add more consumer instances or make each consumer faster, for example by writing to the database in batches.

This short Python example shows the first method. The queue holds at most 10 items, so `put` waits when the slow consumer falls behind:

```python
import asyncio

async def producer(queue):
    for i in range(100):
        await queue.put(i)  # waits while the queue already holds 10 items
        print(f"produced {i}")

async def consumer(queue):
    while True:
        item = await queue.get()
        await asyncio.sleep(0.1)  # slow work, such as a database write
        print(f"consumed {item}")
        queue.task_done()

async def main():
    queue = asyncio.Queue(maxsize=10)
    asyncio.create_task(consumer(queue))
    await producer(queue)
    await queue.join()

asyncio.run(main())
```

If you remove `maxsize=10`, the producer puts all 100 items into memory at once. With 100 items that is harmless. With millions of events per hour, the same code runs out of memory.

## Things to watch

- Monitor the size of each buffer or the consumer lag. A value that grows steadily means that the consumer is too slow, even before anything fails.
- A blocked producer still has to put its own input somewhere. At the start of the chain, you must decide whether to reject requests, for example with an HTTP 429 "Too Many Requests" response, or to store them.
- More consumers help only if the stage after them can also handle the extra load. If the database is the slow part, ten consumers can overload the database.
