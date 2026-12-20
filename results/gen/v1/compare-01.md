Most small teams should pick a traditional CRUD design. Event sourcing adds a lot of work to build and run. A small team should choose it only when the product needs a full history of changes as a core feature.

## What each design stores

In a CRUD design, the database stores the current state of each record. CRUD stands for create, read, update, delete. When a customer changes an address, the application updates the address column in place. The old address is gone unless you add an audit table.

In event sourcing, the database stores a list of events that describe each change. Examples are `AccountOpened`, `MoneyDeposited`, and `MoneyWithdrawn`. The application never updates or deletes an event. To get the current state, the application replays the events for that record. For queries, most systems also build separate read tables, called projections, from the events.

## Comparison

| Topic | CRUD | Event sourcing |
|---|---|---|
| History of changes | Lost, unless you add audit tables | Complete, by design |
| Read queries | Direct SQL on current tables | Need projections that you build and maintain |
| Consistency of reads | Reads see the latest write | Projections often lag behind the events by a short time |
| Schema changes | Run a migration on the tables | Old events stay in the old format, so code must read every past version |
| Fixing bad data | Update the row | Write a new correcting event |
| Deleting personal data (GDPR) | Delete the row | Hard, because events are permanent. Teams often use encryption with deletable keys |
| Tools and libraries | Every framework and ORM supports it | Fewer tools. Many developers have never used it |
| Debugging | Inspect the current row | You can replay events to see how a state arose, but more parts can fail |

## Where event sourcing helps

Event sourcing gives real value in these cases:

- The law or the business requires a full, trustworthy audit trail. Examples are banking, accounting, and medical records.
- The business needs to ask questions about past states. An example is "What did this order look like on March 3?"
- The domain is naturally a series of events, such as a ledger or a workflow with many steps.
- Many other services need to react to each change.

## Why CRUD fits a small team better

A small team has limited time. Event sourcing requires the team to build and operate several extra parts. These include an event store, projections, a way to rebuild projections, snapshot logic for long event lists, and versioning for event schemas. Each part needs code, tests, and monitoring. Developers also need time to learn the design, and new hires may not know it.

A CRUD design lets the team use standard tools and ship features faster. If the team needs some history, it can add an audit log table or use database triggers. If the team needs to send events to other services, it can use the transactional outbox pattern. Both options are much smaller than full event sourcing.

## A middle option

A team can use event sourcing for one part of the system and CRUD for the rest. For example, a team can event-source the payment ledger and keep user profiles in normal tables. This limits the extra work to the part that needs a history.

## Recommendation

Start with CRUD. Add an audit table if you need to know who changed what. Choose event sourcing only if you can name a specific requirement that CRUD with an audit table cannot meet, and if at least one person on the team has built an event-sourced system before.
