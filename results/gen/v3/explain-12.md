An idempotency key is a unique ID that the client sends with a payment request. The server stores the result of the first request with that key. If the same key arrives again, the server returns the stored result and does not charge the customer a second time. This lets the client retry a request safely when it does not know whether the first attempt worked.

## The problem it solves

Network calls can fail after the server has done the work. Consider this sequence:

1. Your service sends "charge $50 to card X" to the payment provider.
2. The provider charges the card.
3. The provider's response is lost, for example because of a timeout or a dropped connection.
4. Your service sees an error. It cannot tell whether step 2 happened.

If your service retries without any protection, the customer might pay $100. If it does not retry, the customer might not pay at all, or might pay while your database says the payment failed. Neither choice is acceptable for payments.

An operation is idempotent when doing it twice has the same effect as doing it once. Setting a value to 5 is idempotent. Adding 5 is not. A charge is naturally not idempotent, so the API uses a key to make it behave that way.

## How it works

The client generates a key, usually a UUID, once for each logical payment. It sends the key in a header with every attempt of that payment:

```http
POST /v1/charges
Idempotency-Key: 6f1c2e9a-3b4d-4c8e-9f2a-1d7e5b3c8a40
Content-Type: application/json

{"amount": 5000, "currency": "usd", "source": "card_123"}
```

The server handles the key like this:

1. It looks up the key in its store.
2. If the key is new, it saves the key with the status "in progress", processes the charge, and saves the response with the key.
3. If the key exists and has a saved response, it returns that saved response. It does not charge again.
4. If the key exists and is still "in progress", it usually returns an error such as HTTP 409, so the client waits and retries later.

A simplified server-side version in Python:

```python
def create_charge(request):
    key = request.headers["Idempotency-Key"]

    # Insert fails if the key already exists (unique constraint).
    inserted = db.insert_if_absent(
        "idempotency_keys",
        key=key,
        status="in_progress",
        request_hash=hash_body(request.body),
    )

    if not inserted:
        record = db.get("idempotency_keys", key)
        if record.request_hash != hash_body(request.body):
            return error(422, "Key reused with different parameters")
        if record.status == "in_progress":
            return error(409, "Request with this key is still processing")
        return record.response

    response = charge_card(request.body)
    db.update("idempotency_keys", key, status="done", response=response)
    return response
```

## Rules for the client

- Generate the key once per payment, before the first attempt. Store it with the order, so that a retry after a crash or restart uses the same key.
- Never generate a new key for a retry. A new key tells the server that this is a new payment.
- Never reuse a key for a different payment. Many servers reject a reused key that comes with a different request body, as the code above does.
- Retry with a growing delay between attempts, for example 1, 2, 4, and 8 seconds.

## Things that go wrong in practice

- Race conditions. Two attempts with the same key can arrive at the same moment. A "check, then insert" sequence lets both through. Use a unique constraint in the database, or an atomic insert, so only one attempt can claim the key.
- Key expiry. Servers keep keys for a limited time. Stripe, for example, keeps them for 24 hours. A retry after the key expires is treated as a new payment.
- Errors from the payment itself. Decide which results you store. Most APIs store the final result, including a card decline, and return it on retry. They usually do not store errors caused by a crash in the middle of processing, so the client can retry those.
- Side effects outside the charge. If your handler also sends an email or writes to another service, those steps must also check the key, or they will run again on a retry.

When you call an external provider such as Stripe or Adyen, read its documentation on idempotency. The header name, how long keys are kept, and which errors are stored all differ between providers.
