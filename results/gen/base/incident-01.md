## Incident summary: card authorization errors

**Date:** [yesterday's date]
**Duration:** 45 minutes (14:02 to 14:47)
**Impact:** The card authorization service returned errors for about 8% of requests.

### What happened
At 14:02, a configuration change reduced the database connection pool for the card authorization service from 50 connections to 5. Under normal load, 5 connections were not enough, so some requests could not get a connection and failed.

### Resolution
We rolled back the configuration change at 14:45. The pool returned to 50 connections, and error rates were back to normal by 14:47.

### Root cause
A configuration change set the connection pool size too low. No check caught the incorrect value before it was deployed, and no alert fired on pool exhaustion.

### Action items
1. Add a validation check for configuration changes that rejects unsafe connection pool values. Owner: [name]. Due: [date].
2. Add an alert that fires when the database connection pool is exhausted. Owner: [name]. Due: [date].
