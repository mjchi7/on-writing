## The core difference

**Traditional CRUD** stores the *current state* of your data. When something changes, you update the row in place. If a customer changes their address, the old address is overwritten.

**Event sourcing** stores the *sequence of changes* (events) that led to the current state. Instead of an `address` column you update, you append events like `CustomerRegistered`, `AddressChanged`, `AddressChanged`. The current state is derived by replaying those events, usually into separate read models (projections) that you query.

## Side-by-side

| | CRUD | Event sourcing |
|---|---|---|
| What's stored | Current state | Full history of changes |
| Audit trail | Must be added separately | Built in |
| Querying | Straightforward SQL | Requires projections / read models |
| Schema changes | Migrations on tables | Event versioning and upcasting; old events live forever |
| Consistency | Usually strong and immediate | Read models often eventually consistent |
| Debugging | Look at the row | Replay events to see how you got there |
| Tooling and familiarity | Ubiquitous; every ORM and framework | Specialized; fewer people have experience |
| Operational complexity | Low | Moderate to high |
| Time-travel queries ("what was the state on March 1?") | Hard | Natural |

## Where event sourcing shines

- **The history is the business.** Accounting ledgers, banking, trading, insurance claims, and other domains where you legally or practically need to know every change and why.
- **Complex domain logic** where understanding the sequence of business events adds real value.
- **Multiple read models.** The same events can feed a search index, an analytics store, and a reporting database.
- **Integration via events.** If you're already publishing domain events to other systems, the event log is a natural source of truth.

## Where it hurts

- **Learning curve.** Concepts like aggregates, projections, snapshots, and eventual consistency take time to learn, and mistakes are costly.
- **Event schema evolution.** You can't just run a migration. Events written two years ago must still be readable, so you need versioning and upcasters.
- **Eventual consistency in the UI.** A user saves something, and the read model may not reflect it for a moment. You have to design around that.
- **Fixing bad data.** You can't simply edit a row; you write compensating events.
- **GDPR and deletion.** "Immutable log" conflicts with the right to be forgotten. There are workarounds (crypto-shredding, for instance), but they add complexity.
- **More moving parts.** Event store, projectors, rebuild tooling, and monitoring for projection lag.

## Which should a small team pick?

**For most small teams, CRUD is the right default.**

The reasons:

1. **Your scarcest resource is time.** Event sourcing adds a significant up-front and ongoing tax, and a small team feels that tax heavily.
2. **Most applications don't need it.** If your main need is "know who changed what and when," you can get that with an audit log table, database triggers, temporal tables (SQL Server, MariaDB, or Postgres extensions), or a change data capture tool, while keeping a normal CRUD model.
3. **Hiring and onboarding are easier.** Every developer understands tables and ORMs.
4. **You can add events later.** You can start publishing domain events from a CRUD system (for example with the transactional outbox pattern) without making the event log your source of truth.

**Consider event sourcing if:**

- Your domain is genuinely event-centric, such as a ledger, a workflow engine, or anything where regulators ask "show me every change."
- Someone on the team has built and operated an event-sourced system before.
- You're willing to apply it to **one bounded context** where it fits, rather than the whole system.

## A pragmatic middle path

- Use **CRUD** for the bulk of the application.
- Add an **audit/history table** or temporal tables for entities where history matters.
- Emit **domain events** via an outbox if other services need to react to changes.
- If one part of the system later proves to need full event sourcing, introduce it there, in isolation.

This gives you most of the practical benefits (auditability, integration) without committing the whole team to the complexity of event sourcing from day one.
