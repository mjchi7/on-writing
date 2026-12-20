The balance lags because our system keeps copies of the account data in several places, and a new transaction reaches those copies a short time after it is recorded. This design is called eventual consistency. It means that every copy will show the correct balance once the update has reached it, but for a short time some copies show the old value.

## A concrete example

Suppose a user has $100 and pays $30 for a coffee.

1. The payment service records the $30 payment in the main database. The true balance is now $70.
2. The payment service sends a message about the payment to the other services.
3. The service that feeds the app's balance screen receives that message and updates its own copy of the balance.

Step 3 usually happens within a fraction of a second. Under heavy load, or when a service restarts, it can take several seconds or longer. If the user opens the app between step 1 and step 3, the screen still shows $100.

The money has moved correctly. Only the number on the screen is late.

## Why the system is built this way

We could make every screen read from the main database at the moment the user opens it. That would remove the lag, but it has costs:

- The main database would receive every balance request from every user. It would answer slowly at peak times, and payments would slow down too.
- If the main database had a problem, the balance screen would stop working as well, instead of showing a slightly old number.
- Services in different regions would have to wait for each other on every request, which adds delay for all users.

Separate copies let each part of the app stay fast and keep working when another part has a problem. The price is a short delay before every copy agrees.

## What you can ask the engineers

These questions help you decide how the product should handle the lag:

- How long is the delay usually, and how long is it in the worst 1% of cases? A typical answer might be "under 1 second usually, up to 30 seconds during incidents."
- Do we alert when the delay goes above a limit?
- Can the app show the user's own recent transactions right away? A common fix is to have the app add a payment to the screen as soon as the user makes it, before the balance service confirms it. Engineers call this "read your own writes."
- Should the screen say "Updated 5 seconds ago" or show a "pending" label on new transactions, so users know the number may change?

Some actions do need the exact current balance, for example the check before a new payment is approved. Those checks read from the main database. Ask the engineers to confirm which screens and checks use the main database and which use a copy.
