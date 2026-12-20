We migrated a bank's core ledger to an event-driven system. It took 14 months.

Here's what I learned:

**1. The hardest part was the data, not the technology.**
Kafka worked fine. The real work was reconciling 20 years of ledger entries with inconsistent formats and undocumented edge cases.

**2. Run both systems side by side for longer than you think you need to.**
We ran the old and new ledgers in parallel for three months and compared every balance every day. We found bugs in week 11 that would have cost us dearly in production.

**3. Design idempotency in from the start.**
Events will be delivered more than once. In a ledger, processing the same event twice means moving money twice. Every consumer has to handle duplicates safely.

**4. Event ordering matters more than you expect.**
A debit that arrives before its matching credit can trigger an overdraft that never really happened. We had to define clear ordering rules per account.

**5. Bring auditors and compliance in early.**
They don't object to event sourcing. They object to surprises. When we involved them early, they became some of the project's strongest supporters.

**6. Migrate one product at a time.**
We started with a low-volume savings product. That let us learn safely before moving current accounts and cards.

The result: balances update in real time, reconciliation now takes minutes instead of overnight, and new products launch faster.

If you're planning a similar migration, I'm happy to compare notes.

#EventDrivenArchitecture #Banking #FinTech #SoftwareEngineering
