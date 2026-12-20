**Incident summary: Card authorization errors on [date]**

**Impact:** Yesterday from 14:02 to 14:47 (45 minutes), the card authorization service returned errors for 8% of requests.

**Cause:** A configuration change lowered the size of the database connection pool from 50 to 5. The connection pool is the set of open database connections that the service reuses for its requests. With only 5 connections, the service could not serve all incoming requests, so it returned errors for some of them.

**Resolution:** We rolled back the configuration change at 14:45. The error rate returned to normal by 14:47.

**Timeline:**

- 14:02: The configuration change took effect, and errors started.
- 14:45: We rolled back the configuration change.
- 14:47: Errors stopped.

**Action items:**

- Add a validation check for configuration changes, so that the deploy process rejects a change like this one before it reaches production. Owner: [name]. Due: [date].
- Add an alert that fires when the connection pool is exhausted, which means that all connections are in use and new requests must wait. This alert will tell the on-call engineer about this kind of problem within minutes. Owner: [name]. Due: [date].
