Here's a way to explain it that should land with a product manager.

## The short version

Our system keeps copies of the balance in more than one place. When a transaction happens, it's recorded in one place first, and the other copies catch up a moment later. During that gap, if the app happens to read from a copy that hasn't caught up yet, the user sees the old balance. Give it a second or two and every copy agrees. That's **eventual consistency**: all copies *will* match, just not instantly.

## An analogy

Think of a company with offices in several cities, each with a whiteboard showing the current sales total. When a sale closes in New York, someone updates the New York whiteboard and then calls the other offices to update theirs. For a few moments, someone looking at the Chicago whiteboard sees an outdated number. Nobody lost the sale; the news just hasn't arrived yet.

## Why we built it this way

It's a deliberate trade-off, not a bug:

- **Speed:** Users can read from a nearby copy instead of waiting on one central database. The app feels faster.
- **Reliability:** If one copy goes down, the others keep serving. The app stays up.
- **Scale:** Spreading reads across copies lets us handle far more users.

The alternative, *strong consistency*, means every read waits until all copies confirm they're in sync. That's slower and more fragile, especially under load or during outages. Distributed systems theory (the CAP theorem, if anyone asks) says you can't have perfect consistency and perfect availability at the same time when the network has problems, so you choose.

## What it means for the product

The data is **not wrong or lost**. The transaction is safely recorded; the display is just briefly behind. The real question for product is: *where does a short lag actually hurt the user?* Some options:

1. **Read-your-own-writes:** After a user makes a payment, route *their* next reads to the primary copy so they immediately see their own change. This fixes the most confusing case ("I just paid and my balance didn't move!") without making everything slower.
2. **Optimistic UI:** Update the balance on screen right away based on the action the user just took, then reconcile with the server.
3. **Pending states:** Show "Pending" or "Updating…" next to recent transactions so the lag is expected rather than alarming.
4. **Strong consistency where it matters:** For critical checks (e.g., "do you have enough funds to send this?"), the backend should already be reading from the authoritative source. That's worth confirming with engineering.

## A one-liner for the PM

"The balance is always correct in our system of record; what you're seeing is a display copy that can lag by a second or two. We chose that for speed and uptime, and we can fix the confusing cases, like showing a user their own recent payment, without giving up those benefits."
