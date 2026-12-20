For most small teams, a traditional CRUD design is the better choice. Pick event sourcing only when a full history of every change is a core requirement of the product, and at least one person on the team has built an event-sourced system before.

## The two designs

CRUD stands for create, read, update, and delete. In a CRUD design, each table row holds the current state of a thing. When something changes, you update the row. The old value is gone unless you save it somewhere else.

For a bank account, the table looks like this:

```
accounts
id  | owner | balance
17  | Ana   | 120.00
```

In event sourcing, you store every change as an event in an append-only log. Append-only means that you add new events and never edit or delete old ones. The events are the source of truth. You compute the current state by replaying the events in order.

```
events for account 17
1  AccountOpened    owner=Ana
2  MoneyDeposited   amount=200.00
3  MoneyWithdrawn   amount=50.00
4  MoneyWithdrawn   amount=30.00
```

Replaying these events gives a balance of 200 − 50 − 30 = 120.

Replaying all events for every query would be slow, so event-sourced systems also build projections. A projection is a separate table that holds the current state in a form that is fast to query. A background process reads new events and updates each projection, usually a short time after the event is saved.

## Comparison

| | CRUD | Event sourcing |
|---|---|---|
| What you store | The current state | Every change, as an event |
| History of changes | Only if you add audit tables | Complete by design |
| Read data right after you write it | Yes | Projections update a short time later, so a read can show old data |
| Change the data model | Run a migration on the table | Old events keep the old format, so the code must read every past format |
| Fix bad data | Update the row | Add a correcting event, because old events can't change |
| Delete a person's data on request, as GDPR requires | Delete the row | Hard, because the log is append-only |
| Tools and frameworks | Every database and ORM | Fewer, more specialized tools |
| Developers who know it | Almost all | Few |
| New reports on past data | Only from the data you kept | You can build a new projection from all past events |

GDPR is the EU data protection law. It gives people the right to have their personal data erased. Event-sourced systems usually handle this by encrypting personal data in events with a key per person, and then deleting the key.

## What event sourcing costs a small team

- Every read model is extra code. Each screen or report needs a projection. Each projection needs code to build it, to rebuild it from scratch, and to monitor how far it is behind the event log.
- Event formats stay forever. When you rename a field, you can't migrate the old events in place. You must keep code for each old format, or write upcasters. An upcaster is a function that converts an event from an old format to the new one when the code reads it.
- Replays get slow. An account with 100,000 events takes time to replay. Teams then add snapshots, which are saved copies of the state at a given event. The code loads the latest snapshot and replays only the events after it.
- Mistakes are hard to undo. A bug that writes wrong events leaves those events in the log for good. You fix the result with correcting events and projection rebuilds.
- Debugging takes practice. To find out why a value is wrong, you read the stream of events for that entity. Developers who are used to reading a single row need time to learn this.

## When event sourcing is worth the cost

- The business already works in terms of events and needs the full history, as in accounting ledgers, payments, or insurance claims.
- Auditors or regulators need to know the exact state of the data on any past date.
- You expect to need many different views of the same data, including views that you can't predict today.

## A middle option

You can get much of the history benefit in a CRUD design at a lower cost. Add a history table that records the old value, the new value, the time, and the user for each change. A database trigger or your application code can fill this table. The CRUD tables stay the source of truth, so the rest of the system stays simple.

You can also use event sourcing for only the part of the system that needs it, such as a payments module, and use CRUD for the rest. Then only that part carries the extra cost.
