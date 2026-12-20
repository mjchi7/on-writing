Last year, my team moved a bank's ledger to an event-driven system. In the old design, services updated the balance tables directly. In the new design, every change to an account is an event, and the system calculates balances from those events.

Here is what I learned.

1. Define the events first. We spent three weeks agreeing on the event schemas with finance and compliance. Those three weeks saved us months of rework later.

2. Run both systems side by side. For two months, the old ledger and the new ledger processed the same transactions. Every night, a job compared the balances. The job found 14 bugs before any customer saw them.

3. Make every consumer idempotent. An idempotent consumer gives the same result if it receives the same event twice. Our message broker sometimes delivered events twice. Without idempotent consumers, some accounts would have shown wrong balances.

4. Plan for replays. Sometimes you need to rebuild a balance from all of its past events. Test how long a full replay takes before you need one in production.

5. Bring the auditors in early. Auditors liked the event log because it records every change to every account. But they needed time to learn how to read it.

The migration took 14 months. We had no data loss and no downtime for customers.

What did you learn from your own migration? I would like to read about it in the comments.

#EventDrivenArchitecture #Banking #SoftwareEngineering

*Note: I used example details, such as the 14 bugs and the 14 months. Replace them with your real numbers and lessons before you post.*
