Both methods stop two transactions from overwriting each other's changes to the same row. Pessimistic locking locks the row before your code changes it, so other transactions must wait. Optimistic locking takes no lock. It checks at write time if another transaction changed the row since you read it, and it rejects your write if so.

Use optimistic locking when conflicts on the same row are rare. Use pessimistic locking when conflicts are frequent and a retry would be expensive.

## The problem that both methods solve

Two users load the same product record, which shows stock = 10. User A sells 3 items and saves stock = 7. User B sells 2 items and saves stock = 8. User B's write replaces User A's write, so the database now shows 8, but the correct value is 5. This error is called a lost update.

## Pessimistic locking

The transaction locks the row when it reads it. Other transactions that try to lock or change the same row wait until the first transaction commits or rolls back.

```sql
BEGIN;
SELECT stock FROM products WHERE id = 42 FOR UPDATE;  -- locks row 42
-- the application computes the new value: 10 - 3 = 7
UPDATE products SET stock = 7 WHERE id = 42;
COMMIT;  -- releases the lock
```

If User B runs the same code at the same time, User B's `SELECT ... FOR UPDATE` waits until User A commits. Then User B reads stock = 7 and writes 5.

Pessimistic locking has these costs:

- Transactions that wait for a lock do no work, so throughput drops when many requests target the same rows.
- Two transactions that lock rows in different orders can deadlock. A deadlock happens when each transaction waits for a lock that the other one holds. The database then cancels one of them with an error, and your code must retry it.
- The lock lasts only as long as one database transaction. You can't keep a row locked while a user looks at an edit form for 5 minutes.

## Optimistic locking

Add a version column to the table. Read the row and its version without a lock. When you write, put the version that you read in the `WHERE` clause and increase the version by 1.

```sql
SELECT stock, version FROM products WHERE id = 42;
-- returns stock = 10, version = 1

UPDATE products
SET stock = 7, version = version + 1
WHERE id = 42 AND version = 1;
```

The database reports how many rows the `UPDATE` changed. If the count is 1, the write succeeded. If the count is 0, another transaction changed the row after you read it. Your code then reads the row again and retries, or it shows the user a message such as "This record changed. Please reload it."

In the example, User A's update succeeds and sets version = 2. User B's update looks for version = 1, finds no matching row, and changes 0 rows. User B's code then reads stock = 7 and version = 2, and it writes stock = 5.

Many ORMs support this pattern. An ORM (object-relational mapper) is a library that maps database rows to objects in your code. For example, JPA and Hibernate use a field marked `@Version`, and Ruby on Rails uses a `lock_version` column.

Optimistic locking has these costs:

- When many transactions write the same row, many writes fail and retry. Each retry repeats the read and the work, so throughput can fall below what pessimistic locking gives.
- Every code path that writes the row must check the version. A single path that updates the row without the check brings back the lost update.

## When to use each

| Situation | Better choice | Reason |
|---|---|---|
| Users edit a record in a form for seconds or minutes | Optimistic | A database lock can't stay open across separate web requests |
| Conflicts on the same row are rare | Optimistic | Nothing waits, and few writes fail |
| Most of the traffic is reads | Optimistic | Reads take no locks |
| Many requests update the same few rows, such as seats for a popular concert | Pessimistic | Optimistic writes would fail and retry again and again |
| The work between the read and the write is expensive to repeat | Pessimistic | A failed optimistic write would waste that work |

Keep pessimistic transactions short. Don't call slow external services, such as a payment API, while you hold a row lock, because every other transaction on that row waits for the call.

## A third option for simple changes

When the new value is simple arithmetic on the old value, a single `UPDATE` statement can do the read and the write in one atomic step. An atomic step is one that the database runs completely or not at all, with no other change in between.

```sql
UPDATE products SET stock = stock - 3 WHERE id = 42 AND stock >= 3;
```

This statement needs no explicit lock and no version column. It prevents the lost update, and the `stock >= 3` condition also stops the stock from going below zero. It works only when the database can compute the new value from the current row.
