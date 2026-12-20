The transactional outbox pattern makes sure that a service updates its database and publishes an event as one unit. Either both happen or neither happens.

## The problem

Many services need to do two things when they handle a request. They write a change to their own database, and they publish an event to a message broker such as Kafka or RabbitMQ. For example, an order service saves a new order and then publishes an `OrderCreated` event.

The database and the broker are separate systems, so one transaction cannot cover both. This leaves two ways to fail:

- The service commits the database change, but then crashes before it publishes the event. Other services never learn about the order.
- The service publishes the event first, but then the database commit fails. Other services act on an order that does not exist.

Distributed transactions, such as two-phase commit, can solve this in theory. In practice, most brokers do not support them, and they are slow and hard to operate.

## The solution

The service adds an `outbox` table to its own database. Then it handles the request in these steps:

1. In one local transaction, the service writes the business change, such as the new order row. In the same transaction, it inserts a row into the `outbox` table that describes the event.
2. The transaction commits. Because both rows are in the same database, both are saved or neither is saved.
3. A separate process, called the relay, reads new rows from the `outbox` table and publishes them to the broker.
4. After the broker confirms receipt, the relay marks the outbox row as sent or deletes it.

The relay can read the outbox in two ways. It can poll the table on a schedule, for example every second. It can also use change data capture (CDC), which reads the database's transaction log. Debezium is a common CDC tool for this purpose.

## What you need to handle

The relay can crash after it publishes an event but before it marks the row as sent. When it restarts, it publishes the same event again. So the pattern gives at-least-once delivery, and consumers must handle duplicates. A common way is to give each event a unique ID and have consumers skip IDs that they have already processed.

Event order also matters. If consumers need events in order, the relay must publish them in the order of the outbox rows, at least for each entity, such as each order ID.

Finally, the outbox table grows over time, so you need a job that deletes old rows that the relay has already sent.
