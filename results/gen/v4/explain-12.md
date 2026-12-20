An idempotency key is a unique ID that the client sends with a request that changes something, such as a payment. The server stores the key with the result of the first request. If the same key arrives again, the server returns the stored result and does not charge the customer a second time. This makes it safe for the client to retry a payment request after a timeout or a network error.

## The problem that the key solves

An operation is idempotent if doing it twice has the same effect as doing it once. A `GET` that reads a payment is idempotent. A `POST /charges` that charges a card is not, because each call creates a new charge.

Retries are normal in payment systems, and they cause double charges. Here is a common case:

1. The client sends `POST /charges` for $50.
2. The server charges the card and commits the charge to its database.
3. The network connection drops before the response reaches the client.
4. The client sees a timeout. It does not know whether the charge succeeded.
5. The client retries, and the server charges the card again.

The customer now pays $100. The client cannot avoid this by never retrying, because then real failures leave orders unpaid.

## How the key works

The client creates one key for each logical operation, such as "pay for order 8812". It usually uses a random UUID, a 128-bit random ID that is practically never repeated. The client sends the key in a header, and it sends the same key on every retry of that operation.

```http
POST /v1/charges
Idempotency-Key: 3f8a2c1e-9b4d-4c7a-a1e2-5d6f7b8c9d0e
Content-Type: application/json

{"amount": 5000, "currency": "usd", "customer": "cus_123"}
```

When the server receives the request, it does the following:

1. It looks up the key in an idempotency table.
2. If the key is not in the table, it records the key, processes the charge, and stores the response with the key.
3. If the key is in the table with a finished response, it returns that stored response without charging again.
4. If the key is in the table but the first request is still running, it returns an error such as `409 Conflict`. The client then waits and retries.

Stripe, Adyen, and many other payment APIs work this way. Stripe uses the `Idempotency-Key` header and keeps keys for at least 24 hours.

## A minimal server sketch

This example uses PostgreSQL. The primary key on the table makes sure that only one request can insert a given key.

```sql
CREATE TABLE idempotency_keys (
    account_id    TEXT        NOT NULL,
    key           TEXT        NOT NULL,
    request_hash  TEXT        NOT NULL,
    status        TEXT        NOT NULL,  -- 'in_progress' or 'done'
    response_code INT,
    response_body JSONB,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (account_id, key)
);
```

```python
def create_charge(account_id, idem_key, body):
    req_hash = sha256(canonical_json(body))

    with db.transaction():
        inserted = db.execute(
            """INSERT INTO idempotency_keys (account_id, key, request_hash, status)
               VALUES (%s, %s, %s, 'in_progress')
               ON CONFLICT DO NOTHING""",
            (account_id, idem_key, req_hash),
        ).rowcount == 1

    if not inserted:
        row = db.fetch_one(
            "SELECT * FROM idempotency_keys WHERE account_id=%s AND key=%s",
            (account_id, idem_key),
        )
        if row.request_hash != req_hash:
            return error(422, "Idempotency key reused with different parameters")
        if row.status == "in_progress":
            return error(409, "A request with this key is still being processed")
        return Response(row.response_code, row.response_body)

    result = charge_card(body)  # call to the card processor

    with db.transaction():
        save_charge(result)
        db.execute(
            """UPDATE idempotency_keys
               SET status='done', response_code=%s, response_body=%s
               WHERE account_id=%s AND key=%s""",
            (result.code, result.body, account_id, idem_key),
        )
    return Response(result.code, result.body)
```

## Details that are easy to get wrong

- The client must create the key once, before the first attempt, and reuse it on every retry. If the client creates a new key for each retry, the key gives no protection.
- Scope the key to the account or API user. Otherwise, two different customers who send the same random key would collide. The primary key `(account_id, key)` does this in the example.
- Store a hash of the request body with the key. If a client sends the same key with a different amount, that is a client bug. Return an error so the bug is visible, instead of returning the old response.
- Decide what to do with a key that stays `in_progress`, for example because the server crashed during the charge. A common approach is to let a background job check the card processor for the charge after a timeout, then mark the key `done` or delete it.
- Do not store responses for errors that the client can fix by retrying, such as a `500` from a temporary outage, unless you are sure that no charge happened. Otherwise, the stored error blocks the retry that would succeed.
- Pass an idempotency key to the card processor too, if the processor supports it. This protects the call between your server and the processor in the same way.
- Delete old keys after a fixed period, such as 24 hours or 7 days. Clients must not retry with a key older than that period.
