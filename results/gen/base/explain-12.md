## The problem idempotency keys solve

Imagine your service calls a payment API to charge a customer $50. You send the request, and then... the connection times out. You never got a response.

What happened? There are two possibilities:

1. The request never reached the payment provider, so no charge was made.
2. The charge **succeeded**, but the response got lost on the way back.

You can't tell which. If you retry, you risk charging the customer twice. If you don't retry, you risk not charging them at all. Neither is acceptable when real money is involved.

Networks fail like this all the time: timeouts, dropped connections, load balancer hiccups, your own process crashing mid-request. So you need a way to retry safely.

## What "idempotent" means

An operation is **idempotent** if doing it multiple times has the same effect as doing it once.

- `GET /orders/123` is naturally idempotent: reading doesn't change anything.
- `PUT /users/42 {name: "Ana"}` is idempotent: setting the name to "Ana" twice is the same as once.
- `POST /charges {amount: 50}` is **not** naturally idempotent: each call creates a new charge.

Idempotency keys make that `POST` behave idempotently.

## How idempotency keys work

The client generates a unique key (usually a UUID) for each *logical operation* and sends it with the request, typically in a header:

```http
POST /v1/charges
Idempotency-Key: 7f3c9a2e-5b1d-4e8a-9c6f-2d4b8e1a3f7c
Content-Type: application/json

{"amount": 5000, "currency": "usd", "customer": "cus_123"}
```

On the server side:

1. **First time the key is seen:** process the request normally, then store the key along with the response (status code and body).
2. **Same key seen again:** don't process it again. Just return the stored response from the first attempt.

So now when your request times out, you retry with **the same key**. If the first attempt succeeded, you get back the original result and no second charge happens. If it never arrived, the retry is processed as the first attempt. Either way, the customer is charged exactly once.

This is how Stripe, Adyen, PayPal, and most serious payment APIs work.

## Rules for using them correctly as a client

- **One key per logical operation, not per HTTP request.** Generate the key when you decide "I want to charge this order," and reuse it for every retry of that action. Generating a new key on each retry defeats the whole purpose.
- **Persist the key before sending.** Store it with the order/payment record in your database. If your service crashes and restarts, it can retry with the same key instead of making a new one.
- **Don't reuse keys for different operations.** Most providers will reject a request if the same key comes in with a different body, since that's almost always a bug.
- **Know the expiry.** Providers keep keys for a limited time (Stripe keeps them for 24 hours). Retries should happen within that window.

A typical pattern:

```python
def charge_order(order):
    if order.idempotency_key is None:
        order.idempotency_key = str(uuid4())
        order.save()  # persist BEFORE calling the API

    return payments.create_charge(
        amount=order.total,
        customer=order.customer_id,
        idempotency_key=order.idempotency_key,
    )
```

## If you're implementing them on the server side

A few things that trip people up:

- **Concurrent duplicates.** Two requests with the same key might arrive at nearly the same time. Use a unique constraint or a lock on the key so only one gets processed; the other should wait or get a `409 Conflict`.
- **Store the result atomically with the side effect.** If you create the charge but crash before saving the key, a retry will charge again. Ideally, record the key and the result in the same database transaction.
- **Scope keys.** Keys should be unique per client/account, not globally, so one customer's key can't collide with another's.
- **Decide what to cache for errors.** Typically you store and replay final results (success or a definitive failure like "card declined"), but you don't lock in transient server errors (500s), so the client can retry those.
- **Validate the request body.** If the same key arrives with different parameters, reject it rather than silently returning the old response.

## The one-sentence summary

An idempotency key is a unique ID the client attaches to a request so the server can recognize retries and return the original result instead of performing the action again, which makes it safe to retry payments without double-charging anyone.
