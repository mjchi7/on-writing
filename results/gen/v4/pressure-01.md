We spent [number] months moving [bank or team name]'s ledger to an event-driven system. In the new design, every change to a balance is an event: a record such as "account 123 debited $50 at 14:02". Services read these events from a shared log and update their own data.

The ledger now handles [number] transactions a day. Here are 5 lessons from the migration.

1. Make every event safe to process twice. Networks fail and consumers retry, so the same event will arrive more than once. We gave each event a unique ID, and the ledger skips any ID it has already posted. Without that check, one retry can debit a customer twice.

2. Keep events in order for each account. If the system processes a withdrawal before the deposit that funds it, the balance check fails. We sent all events for one account to the same partition, so one consumer processes them in the order they happened.

3. Run the old and new ledgers side by side. For [number] weeks, both systems processed the same transactions. A daily job compared every account balance to the cent. It found [number] differences before go-live, and each one was a real bug.

4. Version your event formats from the first day. The format of an event will change. Consumers that you don't control may still read the old format for months, so every event carries a version number.

5. Test a full replay before you need one. A replay rebuilds all balances from the event log. Our first full replay took [time]. We cut that to [time] before launch, because a slow replay means a slow recovery.

If I did it again, I would [one thing you would change].

What did your team learn from a migration like this?

#EventDrivenArchitecture #Banking #SoftwareEngineering

---

Replace each [placeholder] with your real numbers. Also change or remove any lesson that doesn't match what your team actually did.
