Here's a draft memo. I left placeholders in square brackets where you need to add your own numbers and details. Real figures from your team will make the case much stronger than general claims.

---

**To:** [Manager's name]
**From:** [Your name]
**Date:** [Date]
**Subject:** Request for two weeks to reduce technical debt in the payment service

I'd like the team to spend two weeks, from [start date] to [end date], on fixing the most costly technical debt in the payment service. We would pause new feature work during that time. I believe this will lower our incident rate and let us ship payment features faster for the rest of the year.

**The current cost**

Over the last [time period], the payment service had [number] incidents. Together they caused [duration] of failed or delayed payments. On-call engineers spent about [number] hours on these incidents.

Feature work is also slowing down. A change to the payment flow takes about [number] days on average. A similar change in [comparable service] takes [number] days. Most of the extra time goes to these problems:

- [Problem 1, for example: the retry logic is copied in three places, so every fix must be made three times.]
- [Problem 2, for example: the service has no integration tests for refunds, so engineers test refunds by hand before each release.]
- [Problem 3, for example: the service still uses version [x] of the payment provider's SDK, which the provider stops supporting on [date].]

**What we will do in the two weeks**

1. [Task 1, with the expected result]
2. [Task 2, with the expected result]
3. [Task 3, with the expected result]

We chose these tasks because they cause the most incidents and the most delay. We will not start a rewrite. Each task is small enough to finish and release within the two weeks.

**What it costs**

The team will not ship new features for two weeks. The only planned feature in that period is [feature name]. It would move from [date] to [new date]. [Add any customer or stakeholder impact, or state that there is none.]

**How we will measure the result**

At the end of the two weeks, I will report on:

- The number of payment incidents in the following [time period], compared with the [time period] before
- The average time to ship a change to the payment flow
- The time that on-call engineers spend on payment issues

If the numbers do not improve, we will use that information to plan differently next time.

I'm happy to go through the details with you this week. Could we decide by [date], so the team can plan the sprint?

[Your name]

---

A few tips before you send it:

- Fill in the incident count and the hours lost first. Managers usually respond most to the cost of the current situation.
- Pick tasks that you can finish in two weeks. If you deliver what you promised, the next request for debt work will be easier.
- If your manager worries about the feature delay, offer a smaller version, such as one week, or one engineer for four weeks.
