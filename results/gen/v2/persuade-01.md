Here is a draft memo. Replace the items in brackets with your real numbers, because specific data will persuade your manager more than general claims.

---

**To:** [Manager's name]
**From:** [Your name]
**Date:** [Date]
**Subject:** Request for two weeks to reduce technical debt in the payment service

## Request

I ask that the payments team spend the two weeks from [start date] to [end date] on technical debt in the payment service. During that time, we would pause new feature work. We would return to the feature roadmap on [date].

## Why we need this time

The payment service has collected problems that now slow us down and put revenue at risk.

- Incidents: The service had [N] production incidents in the last [3] months. [N] of them caused failed or delayed payments. The worst one lasted [X] hours and affected about [$Y] in transactions.
- Delivery speed: Changes to the service now take about [X] days to ship. Similar changes in other services take [Y] days. Most of the extra time goes to manual testing, because the service has few automated tests.
- On-call load: Engineers spent [X] hours last quarter on pages from this service. Many pages came from the same [two] known causes.
- Risk: The service uses [library or runtime version], which stops receiving security updates on [date]. The PCI audit in [month] will flag this.

## What we will do

We will focus on the changes that remove the most risk and time:

1. Add automated tests for the refund and retry logic, which caused [N] of the recent incidents.
2. Upgrade [library or runtime] to a supported version.
3. Fix the [timeout or retry] bug that causes most of the repeat pages.
4. Remove the old [payment provider] code path, which no customer has used since [date].

## Expected results

After the two weeks, we expect fewer incidents, fewer on-call pages, and faster delivery of payment features. We will track the incident count, on-call hours, and the time from merge to deploy. I will report these numbers to you after 30 and 90 days, so you can see whether the work paid off.

## Cost to the roadmap

The two weeks will delay [feature name] by about two weeks. I have talked with [product manager], and they agree that this delay is acceptable. If you prefer, we can split the work into two separate one-week blocks over the next month.

I'm happy to discuss this in our next one-on-one or at any time this week.

[Your name]
