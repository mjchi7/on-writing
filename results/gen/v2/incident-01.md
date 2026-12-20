## Incident summary: card authorization errors

**Date:** [yesterday's date]
**Duration:** 14:02 to 14:47 (45 minutes)

### Impact

The card authorization service returned errors for 8% of requests during this period.

### Cause

A config change lowered the size of the database connection pool from 50 to 5. With only 5 connections, the service could not handle the normal load, so some authorization requests failed.

### Resolution

We rolled back the config change at 14:45. The error rate returned to normal by 14:47.

### Action items

- Add a validation check that rejects unsafe config values, such as a connection pool that is too small, before the change reaches production.
- Add an alert that fires when the service uses all the connections in the pool.
