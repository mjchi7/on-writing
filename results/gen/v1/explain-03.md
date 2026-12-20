Both methods stop two transactions from overwriting each other's changes to the same row. Pessimistic locking blocks other transactions before they can change the row. Optimistic locking lets all transactions proceed and then checks for a conflict when a transaction writes.

Use pessimistic locking when conflicts are frequent or a retry is expensive. Use optimistic locking when conflicts are rare and a retry is cheap.

## Pessimistic locking

A transaction takes a lock on the row when it reads the row. Other transactions that want to change the row must wait until the first transaction commits or rolls back.

In SQL, you usually do this with `SELECT ... FOR UPDATE`:

```sql
BEGIN;
SELECT balance FROM accounts WHERE id = 42 FOR UPDATE;
-- other transactions that try to lock row 42 wait here
UPDATE accounts SET balance = balance - 100 WHERE id = 42;
COMMIT;
```

Advantages:

- The database prevents the conflict, so your code does not need retry logic.
- Each transaction succeeds on the first try, unless a deadlock occurs.

Disadvantages:

- Transactions wait for each other, so throughput drops when many transactions touch the same rows.
- Two transactions can lock rows in opposite order and wait for each other forever. This is a deadlock. The database then aborts one of them, so you still need to handle that error.
- The lock stays held for the whole transaction. If the transaction waits for a user or a slow network call, other transactions wait too.

## Optimistic locking

The application does not lock the row when it reads. Instead, each row has a version number or a timestamp. When the application writes, it checks that the version has not changed since the read.

```sql
-- read
SELECT balance, version FROM accounts WHERE id = 42;
-- returns balance = 500, version = 7

-- write
UPDATE accounts
SET balance = 400, version = 8
WHERE id = 42 AND version = 7;
```

If the update changes zero rows, another transaction changed the row first. The application must then read the row again and retry, or report the conflict to the user. Many ORMs do this for you. Examples are the `@Version` annotation in JPA and Hibernate, and the `lock_version` column in Rails.

Advantages:

- Readers do not block writers, and writers do not block readers. So throughput is high when conflicts are rare.
- No locks are held between the read and the write. This makes the method work well for long user edits, such as a form that stays open for ten minutes.
- Deadlocks from row locks cannot occur.

Disadvantages:

- Your code must detect a failed update and retry it or show an error.
- When conflicts are frequent, many transactions do their work and then throw it away. This wastes time and can be slower than pessimistic locking.

## When to use each

Use optimistic locking when:

- Most transactions touch different rows. Typical web applications fit this case.
- The time between the read and the write is long, for example while a user edits a record.
- A retry is cheap, or the user can simply resubmit.

Use pessimistic locking when:

- Many transactions update the same few rows. Examples are a stock counter for a popular product or a shared account balance.
- A retry is expensive, for example because the transaction calls an external payment service.
- The transaction is short and runs entirely inside the database.

If you are not sure, start with optimistic locking. Then measure how often updates fail. If the failure rate becomes high for certain rows, switch those code paths to pessimistic locking.
