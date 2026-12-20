Both methods stop two transactions from overwriting each other's changes to the same row. Pessimistic locking locks the row before you change it, so other writers must wait. Optimistic locking lets everyone read without a lock. Then it checks at write time whether someone else changed the row, and it rejects the write if so.

Use pessimistic locking when conflicts are frequent or a retry is expensive. Use optimistic locking when conflicts are rare and you can retry cheaply.

## Pessimistic locking

The transaction takes a lock when it reads the row. The database holds the lock until the transaction commits or rolls back. Other transactions that want to change the row wait for the lock.

```sql
BEGIN;
SELECT balance FROM accounts WHERE id = 42 FOR UPDATE;
-- the application computes the new balance
UPDATE accounts SET balance = 70 WHERE id = 42;
COMMIT;
```

`FOR UPDATE` locks row 42. If a second transaction runs the same `SELECT ... FOR UPDATE`, it blocks until the first transaction commits. Then it reads the new balance.

## Optimistic locking

The table has a version column, or the application compares a timestamp or the old values. The application reads the row and its version without a lock. When it writes, it includes the old version in the `WHERE` clause.

```sql
SELECT balance, version FROM accounts WHERE id = 42;
-- returns balance = 100, version = 7

UPDATE accounts
SET balance = 70, version = 8
WHERE id = 42 AND version = 7;
```

If another transaction already changed the row, the version is now 8, so the `UPDATE` matches 0 rows. The application sees "0 rows updated" and must decide what to do. Usually it reads the row again and retries, or it shows an error to the user.

Many ORMs support this directly. For example, JPA uses a field marked `@Version`, and Rails uses a `lock_version` column.

## Comparison

| | Pessimistic | Optimistic |
|---|---|---|
| When it detects a conflict | Before the change, by blocking | At write time, by checking the version |
| Cost when there are no conflicts | Lock overhead and waiting | Almost none |
| Cost when conflicts are frequent | Waiting, but each transaction succeeds | Many failed writes and retries |
| Risk of deadlocks | Yes | No row locks held between read and write, so no deadlocks from this pattern |
| Works across user think time (for example, an edit form open for 5 minutes) | Poorly, because the lock is held the whole time | Well |
| Extra schema needs | None | A version or timestamp column |

## When to use each

Use pessimistic locking when:

- Many transactions update the same rows at the same time. Examples are an inventory count for a popular product, or a counter for ticket seats.
- A failed transaction is expensive to redo. An example is a transaction that also calls an external payment API.
- The transaction is short. The lock is then held only for milliseconds.

Use optimistic locking when:

- Conflicts are rare. Examples are users who edit their own profiles, or admins who edit different records.
- The time between read and write is long. An example is a web form that a user fills in for several minutes. A database lock held across that time would block other users and hold a connection open.
- The application runs across several requests or services. A single database transaction cannot span them.

## Caveats

- With pessimistic locking, always lock rows in the same order in every code path. If transaction A locks row 1 then row 2, and transaction B locks row 2 then row 1, they can deadlock. The database then aborts one of them.
- Set a lock timeout, such as `lock_timeout` in PostgreSQL or `innodb_lock_wait_timeout` in MySQL. Without one, a stuck transaction can block other requests for a long time.
- With optimistic locking, your code must handle the failed update. If the code ignores the "0 rows updated" result, you lose the write without any error.
- Limit the number of retries for optimistic locking. If conflicts are frequent, retries add load, and some requests may fail many times.
- The isolation level matters as well. For example, PostgreSQL's `SERIALIZABLE` level detects some conflicts for you and makes the transaction fail. You then retry it in the same way as an optimistic lock failure.
