Both methods stop two transactions from overwriting each other's changes. Pessimistic locking locks a row before you change it, so other transactions must wait. Optimistic locking does not lock the row. Instead, it checks at write time whether another transaction changed the row since you read it, and it rejects your write if so.

## Pessimistic locking

A transaction takes a lock on the rows that it plans to change. In SQL, you usually do this with `SELECT ... FOR UPDATE`. Other transactions that try to change or lock the same rows wait until the first transaction commits or rolls back.

- Conflicts cannot cause a failed write, because only one transaction can hold the lock.
- Other transactions wait, so throughput drops when many of them want the same rows.
- Two transactions can deadlock if each one holds a lock that the other needs. The database then aborts one of them.
- You must keep the transaction short. A lock held during a slow network call or a user action blocks everyone else.

## Optimistic locking

Each row has a version number or a timestamp column. The application reads the row and remembers the version. When it writes, it adds a condition to the update:

```sql
UPDATE accounts
SET balance = 90, version = 8
WHERE id = 42 AND version = 7;
```

If another transaction changed the row first, the version is no longer 7, so the update changes zero rows. The application sees this result and then retries, merges the changes, or shows an error to the user.

- No transaction waits for a lock, so reads and writes stay fast when conflicts are rare.
- When conflicts are frequent, many writes fail and retry, and the total work goes up.
- The application must handle the failed write. Many ORMs, such as Hibernate and Entity Framework, have built-in support for this.

## When to use each

Use optimistic locking when two transactions rarely change the same row at the same time. Typical cases are user profile edits, content management, and most web forms. It also works well when the time between the read and the write is long, for example when a user keeps an edit form open for several minutes. A database lock should not stay open that long.

Use pessimistic locking when many transactions compete for the same rows, or when a failed write is expensive to retry. Typical cases are the stock count of a popular product during a sale, a sequence of ticket or seat numbers, and a job queue in which workers claim rows. It also fits when the transaction is short and runs entirely inside the database.

If you are not sure, start with optimistic locking. It is simpler to run because it cannot cause deadlocks or long waits. If you later see a high rate of version conflicts on a specific table, switch that table to pessimistic locking.
