Both are strategies for preventing concurrent transactions from clobbering each other's changes. They differ in *when* they deal with conflicts.

## Pessimistic locking

**Assumption:** conflicts are likely, so prevent them up front.

You lock the data when you read it, and other transactions that want to modify it have to wait until you're done.

```sql
BEGIN;
SELECT balance FROM accounts WHERE id = 42 FOR UPDATE;  -- row is now locked
-- ... compute new balance ...
UPDATE accounts SET balance = 150 WHERE id = 42;
COMMIT;  -- lock released
```

Any other transaction that tries `SELECT ... FOR UPDATE` or `UPDATE` on row 42 blocks until this one commits or rolls back.

**Pros**
- Conflicts simply can't happen on locked rows; no retry logic needed.
- Predictable behavior under heavy contention.

**Cons**
- Reduced concurrency: transactions wait on each other.
- Deadlock risk when transactions lock rows in different orders.
- Locks held for a long time (e.g., across a user's think-time or a slow network call) can cause severe blocking.
- Doesn't work across separate requests in a stateless web app, because the lock only lives as long as the transaction.

## Optimistic locking

**Assumption:** conflicts are rare, so don't lock; just check for them at write time.

You typically add a `version` column (or use a timestamp). You read the row along with its version, then make the update conditional on the version not having changed.

```sql
-- Read
SELECT balance, version FROM accounts WHERE id = 42;
-- returns balance = 100, version = 7

-- Write
UPDATE accounts
SET balance = 150, version = 8
WHERE id = 42 AND version = 7;
```

If the update affects **0 rows**, someone else modified the row in the meantime. Your application then decides what to do: retry, merge, or report a conflict to the user.

Most ORMs support this directly: JPA/Hibernate's `@Version`, Rails' `lock_version`, Entity Framework's concurrency tokens, Django via libraries, and so on.

**Pros**
- No blocking; readers and writers don't wait on each other.
- No deadlocks from application-level locking.
- Works across requests. You can send the version to a client, let the user edit for ten minutes, and check it on save.
- Scales well when conflicts are rare.

**Cons**
- You need conflict handling code (retries or user-facing errors).
- Under high contention, many transactions fail and retry, wasting work, and throughput can collapse.
- Work done before the failed write gets thrown away.

## When to use each

**Use optimistic locking when:**
- Conflicts are uncommon (most web apps, most CRUD data).
- The "transaction" spans user interaction, like editing a form, a document, or a settings page.
- You want high concurrency and reads vastly outnumber conflicting writes.
- Retrying is cheap, or showing "someone else changed this, please reload" is acceptable.

**Use pessimistic locking when:**
- Contention on the same rows is high, such as a hot counter, inventory for a popular item during a flash sale, or seat booking.
- A failed attempt is expensive to redo, or retrying isn't acceptable.
- You need strict ordering or must guarantee that the operation proceeds once started.
- The critical section is short and fully inside one database transaction.

## Practical tips

- **Default to optimistic** for typical application entities. It's simpler to reason about at scale and avoids blocking.
- **Keep pessimistic locks short.** Never hold a `FOR UPDATE` lock while waiting on a user, an external API, or anything slow.
- **Lock in a consistent order** if you lock multiple rows pessimistically, to avoid deadlocks.
- **Consider `NOWAIT` or `SKIP LOCKED`** (PostgreSQL, MySQL 8+, Oracle) for job queues and similar patterns where you'd rather skip a locked row than wait.
- **Sometimes you need neither.** An atomic update like `UPDATE accounts SET balance = balance - 50 WHERE id = 42 AND balance >= 50` avoids the read-modify-write cycle entirely, so there's nothing to race on.
- **Isolation levels matter too.** Under `SERIALIZABLE`, the database itself detects some conflicts and aborts transactions, which behaves a lot like optimistic concurrency at the database level.

A quick rule of thumb: if two users are unlikely to touch the same row at the same moment, go optimistic. If they're very likely to, and the critical section is short, go pessimistic.
