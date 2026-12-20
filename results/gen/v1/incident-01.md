## Incident summary: card authorization errors

**Date:** [yesterday's date]
**Duration:** 14:02 to 14:47 (45 minutes)

### Impact

The card authorization service returned errors for 8% of requests.

### Cause

A config change lowered the size of the database connection pool from 50 connections to 5. With only 5 connections, the service could not handle all requests. As a result, some requests failed.

### Resolution

We rolled back the config change at 14:45. The error rate returned to normal at 14:47.

### Action items

- Add a validation check that rejects unsafe values in config changes.
- Add an alert that fires when the database connection pool has no free connections.
