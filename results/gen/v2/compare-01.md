A small team should pick a traditional CRUD design in most cases. Event sourcing adds a lot of work, and it pays off only when the business needs a full history of changes or needs to rebuild past states often.

## How the two designs store data

In a CRUD design, each table holds the current state of each record. When a customer changes an address, the application updates the address column in place, and the old value is gone unless you add an audit table.

In event sourcing, the application stores a list of events instead of the current state. Examples are `AccountOpened`, `MoneyDeposited`, and `AddressChanged`. The application never changes or deletes an event. To get the current state of an account, it reads all events for that account and applies them in order. Most systems also build separate read tables, called projections, so that queries do not replay events every time.

## Where event sourcing helps

- You get a complete history of every change for free. This helps in finance, healthcare, and other areas with strict audit rules.
- You can rebuild the state as it was at any past time. This helps when you debug a problem or answer a question like "what was this balance on March 1?".
- You can add a new projection later and fill it by replaying old events.
- Other services can subscribe to the events, so integration between services is simpler.

## What event sourcing costs

- Most developers know CRUD well, but few have built an event-sourced system. The team will need time to learn it.
- Queries need projections. Projections are updated after the events are saved, so reads can show old data for a short time. The team must design the user interface for this delay.
- Event formats change over time. Old events stay in the store, so the code must handle every past version of every event.
- Fixing bad data is harder. You cannot edit a row, so you must write new events that correct the old ones.
- Tooling is less mature. ORMs, admin panels, and reporting tools assume a CRUD database.

## Recommendation

Choose CRUD if your main need is to store and show the current state of business records. Add an audit table or a change log to the few tables that need history. This gives most of the audit benefit at a small cost.

Choose event sourcing only if at least one of these is true: the history is a core product feature, a regulator requires a full and unchangeable record, or the business often asks how the state looked in the past. Even then, apply event sourcing only to the part of the system that needs it, such as the ledger, and keep the rest in CRUD.
