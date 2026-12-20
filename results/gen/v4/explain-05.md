The transactional outbox pattern lets a service save a change to its database and publish a message about that change, with a guarantee that both happen or neither happens. The service writes the message into an "outbox" table in the same database transaction as the business data. A separate process then reads the outbox table and sends the messages to the message broker, such as Kafka or RabbitMQ.

## The problem: dual writes

Many services must do two things when something happens. They update their own database, and they publish an event to tell other services. For example, an order service saves a new order and then publishes an `OrderCreated` event, so that the payment service can charge the customer.

A database transaction is a group of changes that the database applies all together or not at all. The database and the message broker are separate systems, and most brokers, including Kafka, can't take part in a database transaction. So the service can't make the save and the publish one atomic step. This leads to failures such as these:

- The service commits the order and then crashes before it publishes the event. The order exists, but the payment service never receives the event, so the customer is never charged.
- The service publishes the event first, and then the database commit fails. The payment service charges the customer for an order that does not exist.
- The broker is unavailable for a minute. The service must either reject the request or save the order without sending the event.

Retry logic in the code does not fix this, because the process can crash between the two steps at any moment.

## How the pattern works

1. The service has an outbox table in its own database.
2. In one transaction, the service writes the business data and inserts the event into the outbox table.
3. A relay process reads unpublished rows from the outbox table and publishes each one to the broker. After the broker confirms receipt, the relay marks the row as published or deletes it.

```sql
BEGIN;
INSERT INTO orders (id, customer_id, total)
VALUES (1001, 55, 49.90);

INSERT INTO outbox (id, aggregate_id, event_type, payload, created_at)
VALUES (gen_random_uuid(), 1001, 'OrderCreated',
        '{"orderId": 1001, "customerId": 55, "total": 49.90}', now());
COMMIT;
```

Both inserts are in one transaction, so the event row exists exactly when the order row exists. If the broker is unavailable, the event stays in the outbox table until the relay can publish it.

Teams build the relay in one of two common ways:

- With polling, the relay runs a query every second or so, such as `SELECT ... FROM outbox WHERE published_at IS NULL ORDER BY created_at LIMIT 100`. Polling is simple to build. It adds a delay up to the length of the poll interval, and the repeated queries add load to the database. If you run several relay instances, add `FOR UPDATE SKIP LOCKED` (supported in PostgreSQL and MySQL 8) so that two instances do not pick the same rows.
- With change data capture (CDC), a tool such as Debezium reads the database's transaction log. The transaction log is the internal file in which the database records every committed change. The tool publishes each new outbox row as a message. CDC gives a lower delay and runs no polling queries, but you must run and monitor one more component.

## What you must handle

- Duplicates. The relay can publish a message and then crash before it marks the row as published. After a restart, it publishes the same message again. So the pattern gives at-least-once delivery, which means that every message arrives, and some arrive more than once. Consumers must be idempotent: processing the same message twice must have the same effect as processing it once. A common method is that each consumer stores the IDs of the events it has processed and skips any ID that it has already seen.
- Order. The relay should publish the events of one entity in the order in which they were created. With Kafka, use the entity ID (here, the order ID) as the message key. Kafka then puts all events for one order in the same partition and keeps them in order. With several relay instances, you need extra care so that two instances do not publish events of the same entity out of order.
- Table growth. Delete published rows, or move them to an archive table, on a schedule. If you don't, the outbox table grows without limit and polling queries become slower.
- Delay. Other services receive the event a short time after the commit. The delay is often milliseconds with CDC and up to the poll interval with polling. Your design must accept that other services see the new order slightly later than the order service does.
