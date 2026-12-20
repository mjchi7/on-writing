The balance lags because the app sometimes reads the balance from a copy of the data that has not received the newest update yet. Engineers call this design "eventual consistency". It means that all copies of the data will show the same value after a short delay, but for that short time, different copies can show different values.

## Why there are several copies

A large app does not keep the balance on only one database server. Usually it has one main database that receives every change, plus several copies of that database, called replicas. The main database sends each change to the replicas. The app reads from the replicas for most screens, because one server cannot answer millions of reads quickly. The replicas also keep the app working if one server fails.

Sending a change to the replicas takes time. Usually it takes milliseconds. Under heavy load, or during network problems, it can take several seconds or more.

Some systems add a second source of delay. The app records each transaction as an event, and a separate job reads those events and recalculates the balance. If that job has a queue of events to process, the balance updates late.

## A concrete example

1. At 10:00:00, a user pays $50 from a $500 balance.
2. The main database records the payment and stores a balance of $450.
3. At 10:00:01, the user opens the home screen. The app reads the balance from a replica.
4. The replica has not received the change yet, so it returns $500.
5. At 10:00:02, the replica receives the change.
6. The user refreshes the screen and sees $450.

No money was lost or created. The main database held the correct balance the whole time. Only the screen showed an older value for about two seconds.

## Why engineers accept the delay

The alternative is to make every read wait until all copies agree, or to send every read to the main database. Both options make the app slower. They also make the app fail more often, because one slow or broken server then blocks every user. With eventual consistency, some screens show a short delay, and in return the app stays fast and available.

The trade is acceptable for some data and not for other data. The app can show a slightly old balance on the home screen. But the payment step must check the real balance in the main database, so that a user cannot spend the same $50 twice. In most payment systems, that check already reads from the main database.

## What the team can change

Each option below reduces the visible lag but has a cost.

| Option | What the user sees | Cost |
|---|---|---|
| Read your own writes: after a user makes a change, send that user's reads to the main database for a few seconds | The user sees the new balance at once | More load on the main database |
| Update the screen in the app: after a payment, the app subtracts the amount locally before the server confirms | The new balance appears at once | The app must correct the screen if the payment fails |
| Show pending transactions: list the payment as "pending" until the replica receives the change | The user sees why the balance has not changed yet | Design and copy work |
| Show the update time: "Balance as of 10:00:01" | The user knows the value may be old | Some users find it confusing |
| Read every balance from the main database | Always the newest value | Slower screens and higher risk of outages |

## Questions to ask the engineers

- How long is the typical delay, and how long is the worst delay in the last month?
- Which screens read from replicas, and which read from the main database?
- Does the payment flow check the balance in the main database?
- Do users complain mostly right after their own transactions? If so, "read your own writes" usually fixes most of the complaints.

If the delay is often more than a few seconds, that is a separate problem. It usually means that the replicas or the event-processing job cannot process changes as fast as they arrive. Engineers should investigate it.
