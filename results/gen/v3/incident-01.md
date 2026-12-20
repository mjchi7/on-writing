## Incident summary: card authorization errors on [date]

**Impact:** From 14:02 to 14:47, the card authorization service returned errors for 8% of requests. The incident lasted 45 minutes.

**Cause:** A config change lowered the size of the database connection pool from 50 connections to 5. With only 5 connections, the service could not handle its normal load, so some requests failed.

**Resolution:** We rolled back the config change at 14:45. The error rate returned to normal by 14:47.

**Action items:**

- Add a validation check for config changes, so that a change like this one fails before it reaches production.
- Add an alert that fires when the connection pool is exhausted.
