We moved a bank's ledger from nightly batch jobs to an event-driven system. It took [number of months]. Here are 5 things I learned.

1. Design the events first. We spent [number of weeks] on the event schemas before we wrote any services. Each later change to a schema cost us far more time than the early design work.

2. Make every consumer idempotent. An idempotent consumer gives the same result if it processes the same event twice. Our message broker delivered some events more than once, and a ledger can't post the same payment twice.

3. Run the old and new systems in parallel. We ran both ledgers side by side for [time period] and compared the balances every day. The comparison found [number] bugs before any customer saw them.

4. Plan for event replay from day one. When a bug corrupted a balance, we fixed the code and replayed the events to rebuild the correct state. Without replay, we would have had to fix the data by hand.

5. Bring in the auditors early. Auditors need to trace every balance back to its source events. We added that trace to the design at the start, so the audit took [time] instead of [time].

The hardest part was the reconciliation between the old and new ledgers. Every mismatch needed a clear owner and a fix.

If you're planning a similar migration, I'm happy to compare notes. What was the hardest part of yours?

#EventDriven #Banking #SoftwareArchitecture
