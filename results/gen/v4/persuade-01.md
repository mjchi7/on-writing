I've marked the facts that only you know with square brackets, such as [number]. Replace them with your real numbers before you send the memo, because the request will be much stronger with real data.

---

**To:** [Manager's name]
**From:** [Your name]
**Date:** [Date]
**Subject:** Request for two weeks to fix technical debt in the payment service

**Request**

I ask for two weeks, from [start date] to [end date], in which the team works only on technical debt in the payment service. Technical debt is code that works today but makes each new change slower and riskier. During those two weeks, we would pause new feature work on the payment service.

**Why now**

The payment service has become slow and risky to change. Here is what we see:

- In the last [number] months, [number] production incidents started in the payment service. Together they caused [number] hours of failed or delayed payments.
- A small change to the payment service now takes about [number] days. A similar change in our other services takes about [number] days.
- [Number] parts of the service have no automated tests. So engineers must test those parts by hand before each release, and bugs still reach production.
- [Specific problem, for example: "The retry logic exists in three copies, and each copy behaves differently."]

Each of these costs the company time and money now, and the cost grows with every feature that we add on top of this code.

**What we will do**

In the two weeks, the team will:

1. Add automated tests to [the most critical parts, for example: payment authorization and refunds].
2. [Second specific task, for example: replace the three copies of the retry logic with one shared module.]
3. [Third specific task, for example: upgrade the outdated database driver that caused the incident on [date].]

We will not change how the service behaves for customers. Each change will go through the normal review and release process.

**What you get**

After the two weeks, we expect:

- Fewer payment incidents, because the riskiest code will have tests.
- Faster feature work on the payment service. Our estimate is that a typical change will take [number] days instead of [number] days.
- Less time spent on manual testing before each release.

We will measure these results and report them to you at [date, for example: one month after the work ends].

**Cost and risk**

The cost is two weeks of feature work from [number] engineers. Feature [name], which is planned for this quarter, would move by two weeks, to [new date]. We will keep one engineer available for urgent production issues during the whole period.

If we do not do this work, the delays and incidents described above will continue, and each new feature will add to them.

**Next step**

Please let me know by [date] if you approve. I'm happy to go through the details in a 15-minute meeting this week.
