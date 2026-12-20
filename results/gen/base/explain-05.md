The **transactional outbox pattern** is a way to reliably update your database *and* publish a message (to Kafka, RabbitMQ, SNS, etc.) as a single atomic operation, without needing distributed transactions.

## The problem: dual writes

Imagine an order service. When a customer places an order, you need to:

1. Insert the order into your database.
2. Publish an `OrderCreated` event so other services (inventory, shipping, email) can react.

The naive approach looks like this:

```python
db.insert(order)
db.commit()
broker.publish(OrderCreated(order))
```

This is a **dual write**, and it can fail in a few ways:

- **The DB commit succeeds, but publishing fails** (broker down, network blip, process crashes in between). The order exists, but no one downstream ever hears about it. Inventory isn't reserved and the confirmation email never goes out.
- **You publish first, then the DB commit fails.** Now downstream services act on an order that doesn't exist.
- **Wrapping both in one transaction** isn't possible in a normal setup. Your database and message broker are separate systems. Two-phase commit (XA) across them exists in theory, but it's slow, complex, and many brokers (like Kafka) don't support it.

So you end up with the database and the event stream disagreeing about what happened.

## The solution: write the message to the database too

Instead of publishing directly, you write the event to an **outbox table** in the same database, inside the same local transaction as your business data:

```sql
BEGIN;
INSERT INTO orders (id, customer_id, total) VALUES (...);
INSERT INTO outbox (id, aggregate_id, event_type, payload, created_at)
  VALUES (..., 'order-123', 'OrderCreated', '{...}', now());
COMMIT;
```

Since both inserts are in one ACID transaction, either both happen or neither does. There's no window where the order exists without its event.

Then a separate process, the **message relay**, reads from the outbox and publishes to the broker:

1. Read unpublished rows from `outbox`.
2. Publish each one to the broker.
3. Mark it as published (or delete it).

## Two common ways to build the relay

**Polling publisher**
A background job periodically runs something like `SELECT * FROM outbox WHERE published = false ORDER BY created_at LIMIT 100`, publishes the rows, and marks them as done. It's simple to build, but it adds some latency and load on the database.

**Change data capture (CDC)**
A tool like **Debezium** tails the database's transaction log (the Postgres WAL or MySQL binlog) and streams new outbox rows to Kafka. This gives lower latency and no polling queries. Debezium even ships with an outbox event router specifically for this pattern.

## Things to be aware of

- **At-least-once delivery.** If the relay publishes a message and then crashes before marking it as sent, it will publish it again after restarting. Consumers must be **idempotent**, for example by tracking processed event IDs.
- **Ordering.** If order matters, publish events per aggregate in order, for example by using the aggregate ID as the Kafka partition key.
- **Table growth.** Clean up published rows periodically, or the outbox table will grow indefinitely.
- **Extra infrastructure.** You now operate a relay process or CDC pipeline, which needs monitoring.

## Related pattern

The mirror image on the consumer side is the **inbox pattern** (or idempotent consumer): the consumer records processed message IDs in its own database, in the same transaction as its business update, so duplicate deliveries are detected and ignored.

## Summary

| | Direct publish | Transactional outbox |
|---|---|---|
| Atomic DB update + event | No | Yes |
| Lost events on crash | Possible | No |
| Phantom events | Possible | No |
| Delivery guarantee | At-most-once (or inconsistent) | At-least-once |
| Complexity | Low | Moderate |

In short, the outbox pattern solves the dual-write problem by turning "update DB and publish message" into "update DB" (one atomic transaction), and then publishing reliably from the database afterward.
