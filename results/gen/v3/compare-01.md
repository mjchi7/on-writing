Most small teams should pick a traditional CRUD design. Event sourcing adds real benefits for audit history and rebuilding past states. It also adds a lot of design work and operational work, and a small team usually cannot spare that effort. Choose event sourcing only when the business itself needs a full history of every change, and you would otherwise have to build that history by hand.

## How each design stores data

In a CRUD design (Create, Read, Update, Delete), each table holds the current state. When a customer changes their address, the application updates the `address` column, and the old value is gone unless you add a separate history table.

In event sourcing, the database stores a list of events, such as `AccountOpened`, `MoneyDeposited`, and `MoneyWithdrawn`. The application never changes or deletes an event. To find the current state, it replays the events for an entity in order. For example, an account with events "opened with $0", "deposited $100", and "withdrew $30" has a balance of $70.

Most event-sourced systems also build "projections". A projection is a separate read model, often a normal table, that the system updates from the events. Queries read from the projections because replaying events for every query would be slow.

## Comparison

| | CRUD | Event sourcing |
|---|---|---|
| What the database stores | Current state | Every change, as events |
| History and audit | Only if you add it | Built in |
| Rebuild the state at a past date | Hard | Replay events up to that date |
| Queries | Plain SQL on tables | Read from projections that you build and maintain |
| Changes to the data model | Migrate the tables | Old events keep their old shape, so you must version events and handle every version |
| Consistency of reads | Read your own write right away | Projections often update with a delay |
| Tools and team experience | Very common | Fewer tools, and fewer engineers have used it in production |
| Effort to build the first version | Low | High |

## Why CRUD fits most small teams

- Every framework, ORM, and admin tool supports CRUD. A new team member can be productive in days.
- You can fix bad data with one `UPDATE` statement. In event sourcing, you must append a correcting event and check that every projection handles it.
- Schema changes are routine. In event sourcing, you cannot change past events, so every event schema change needs an upcaster or a versioned handler.
- Projections that update with a delay cause bugs. For example, a user saves a form and then sees the old value on the next page.

If you need some history in a CRUD system, you can add it cheaply. Options are an audit table that triggers fill, or temporal tables in SQL Server, MariaDB, or with a PostgreSQL extension. You can also add the transactional outbox pattern to publish events to other services, without making events the source of truth.

## When event sourcing is worth the cost

- The domain is about changes over time, and the law or the business requires a full history. Examples are accounting ledgers, banking, and insurance claims.
- You often need to answer "what did the system believe on date X?"
- Several parts of the business need very different read models from the same data, and you expect to add new read models later.

Even then, use event sourcing only for the part of the system that needs it. For example, the ledger can be event-sourced while user profiles and settings stay in CRUD tables.

## A practical rule

If you cannot name a concrete business requirement that event sourcing meets and CRUD with an audit table does not meet, pick CRUD. You can move one part of the system to event sourcing later if such a requirement appears.
