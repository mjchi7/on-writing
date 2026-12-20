Last year, my team migrated a bank's ledger to an event-driven system. Here are 5 lessons I learned.

1. Define the events before you write code. We spent 3 weeks agreeing on event names, fields, and versions with every team that would read them. Those 3 weeks saved us months of fixes later.

2. Make every consumer idempotent. An idempotent consumer gives the same result when it receives the same event twice. In a ledger, a duplicate event can mean a duplicate payment, so we tested this case before anything else.

3. Run the old and the new ledger in parallel. For 2 months, both systems processed every transaction. Each night, a job compared the balances of the two systems. We switched over only after the balances matched for 30 days in a row.

4. Plan how to replay events. At some point, you will need to rebuild a balance from its events. We built and tested the replay tool early, and we used it 4 times during the migration.

5. Explain eventual consistency to the business. In an event-driven system, some views update a few seconds after a transaction. Our operations team needed to know this before go-live, so that they did not report correct balances as errors.

The migration took longer than we planned. But we now add new services without changes to the ledger, and month-end close takes hours instead of days.

What did you learn from your own migrations? I'd like to hear about them in the comments.

#EventDrivenArchitecture #Banking #SoftwareEngineering
