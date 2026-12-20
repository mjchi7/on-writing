The transactional outbox pattern lets a service update its database and publish a message, such as an event to Kafka, without losing either one. The service writes the message into an "outbox" table in the same database transaction as the business data. A separate process then reads the outbox table and sends the messages to the broker.

## The problem it solves

Many services must do two things when something happens. For example, an order service must save a new order in its database and publish an `OrderCreated` event so that other services can react.

The database and the message broker are two separate systems. One transaction cannot cover both of them, so you can get one write without the other:

```python
db.insert(order)          # step 1
db.commit()
broker.publish(event)     # step 2
```

If the service crashes after the commit but before `publish`, the order exists, but no other service receives the event. The inventory service never reserves stock, and the email service never sends a confirmation.

If you reverse the order and publish first, the opposite problem can occur. Other services receive an event for an order that the database rolled back.

People call this the "dual write" problem. Retries in application code do not fully fix it, because the process can crash between the two steps at any time.

## How the pattern works

1. The service starts a database transaction.
2. It writes the business data, for example a row in `orders`.
3. In the same transaction, it inserts the event into an `outbox` table.
4. It commits. The database now holds both rows, or neither row.
5. A relay process reads new rows from `outbox` and publishes each one to the broker.
6. After the broker confirms the message, the relay marks the outbox row as sent or deletes it.

```sql
BEGIN;
INSERT INTO orders (id, customer_id, total) VALUES (1001, 55, 49.90);
INSERT INTO outbox (id, aggregate_id, event_type, payload, created_at)
VALUES (gen_random_uuid(), 1001, 'OrderCreated',
        '{"orderId":1001,"total":49.90}', now());
COMMIT;
```

There are two common ways to build the relay:

- **Polling.** A background job runs a query such as `SELECT ... FROM outbox WHERE sent_at IS NULL ORDER BY created_at LIMIT 100` every second or so.
- **Change data capture (CDC).** A tool such as Debezium reads the database's transaction log and publishes each new outbox row. This adds less load to the database and has lower delay than polling.

## Caveats

- **The pattern gives at-least-once delivery.** The relay can publish a message and then crash before it marks the row as sent. After a restart, it publishes the message again. So every consumer must handle duplicates. A common method is to store the IDs of processed events and skip any ID that it has already seen.
- **Ordering needs care.** If you run several relay instances, they can publish events out of order. Publish events for the same entity in order, for example by using the entity ID as the Kafka message key.
- **The outbox table grows.** Delete or archive sent rows on a schedule.
- **Events arrive with a delay.** With polling, the delay is at least the polling interval. Consumers must accept that the event arrives some time after the database commit.
- **The pattern adds parts to run.** You need the outbox table, the relay, and monitoring for the relay. Alert on the age of the oldest unsent row, because a stopped relay causes no errors in the main service.
