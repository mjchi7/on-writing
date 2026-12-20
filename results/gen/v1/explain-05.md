The transactional outbox pattern lets a service update its database and publish a message, such as an event to Kafka or RabbitMQ, without losing either one. The service writes the message to an "outbox" table in the same database transaction as the business data. A separate process then reads the outbox table and sends the messages to the message broker.

## The problem: the dual write

Many services must do two things when a request arrives:

1. Save a change in their own database. For example, an order service inserts a new order.
2. Publish an event so that other services learn about the change. For example, it publishes `OrderCreated`.

The database and the message broker are two separate systems. One transaction cannot cover both. So the service can fail between the two steps:

- The service commits the order, then crashes before it publishes the event. The order exists, but the other services never hear about it. For example, the shipping service never ships the order.
- The service publishes the event first and then fails to commit the order. Now the other services act on an order that does not exist.

Retries do not solve this fully. If the process crashes, the retry logic in memory is lost too. Distributed transactions, such as two-phase commit, can cover both systems. But many message brokers do not support them, and they are slow and complex to run.

## How the pattern works

1. The service starts a database transaction.
2. In that transaction, it writes the business change, for example a row in the `orders` table.
3. In the same transaction, it inserts a row into an `outbox` table. The row holds the event type, the payload, and an ID.
4. The service commits the transaction. Both rows are saved, or neither is saved.
5. A separate process, called the relay or the message relay, reads new rows from the outbox table.
6. The relay publishes each message to the broker.
7. After the broker confirms receipt, the relay marks the row as sent or deletes it.

The relay can read the outbox table in one of two ways:

- With polling, the relay queries the table every few seconds for unsent rows. This is simple to build.
- With change data capture (CDC), a tool such as Debezium reads the database's transaction log and publishes each new outbox row. This gives lower delay and puts less load on the database.

## What the pattern guarantees

The pattern guarantees that every committed change gets its event published at least once. It also guarantees that no event is published for a change that was rolled back.

The pattern does not guarantee exactly-once delivery. The relay can publish a message and then crash before it marks the row as sent. After a restart, it publishes the same message again. So consumers must handle duplicates. A common method is to store the IDs of the messages that a consumer has already processed and skip any ID it has seen.

## Other points to plan for

- If consumers need events in order, the relay must publish rows in the order of insertion. It must also send events for the same entity to the same partition.
- You need a job that deletes old sent rows, or the outbox table grows without limit.
- Events arrive a little later than with a direct publish, because of the polling interval or the CDC pipeline.
