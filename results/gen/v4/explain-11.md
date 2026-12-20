A p-value tells you how surprising your test result would be if the change had no real effect. More precisely, it is the probability of seeing a difference at least as large as the one you measured, assuming that version A and version B truly perform the same. A small p-value means that a difference this large would be rare under that assumption, so the assumption is probably wrong.

## A worked example

Suppose your test sends 20,000 users to each version.

- Version A: 2,000 users convert, so the conversion rate is 10.0%.
- Version B: 2,120 users convert, so the conversion rate is 10.6%.

Even if A and B were identical, the two groups would not get exactly the same rate. Random differences between the users in each group always create some gap. The p-value answers this question: if A and B are identical, how often would random variation alone produce a gap of 0.6 percentage points or more?

For these numbers, the p-value is about 0.05. So if B had no real effect, you would see a gap this large in about 5% of tests like this one.

Most teams use 0.05 as the cutoff. If the p-value is below 0.05, the report calls the result "statistically significant", and the team treats the effect as real.

## What a p-value does not tell you

People often misread the p-value in the ways below, so the difference matters for your decisions.

- A p-value of 0.05 does not mean that there is a 5% chance that B has no effect. It assumes that B has no effect and then measures how unusual your data is. The probability that B really works depends also on how likely the change was to work before the test.
- A p-value does not tell you how large the effect is. With millions of users, a 0.01% difference in conversion can have a tiny p-value but no business value. Look at the size of the difference and its confidence interval. The confidence interval is the range of effect sizes that fit the data, for example "B is between 0.0 and 1.2 percentage points better".
- A p-value above 0.05 does not prove that A and B are the same. It can mean that the test had too few users to detect a real but small difference.

## Mistakes that make p-values wrong

- Checking the results every day and stopping as soon as p falls below 0.05. The p-value moves up and down by chance during a test. If you stop at the first low value, you will declare many false winners. Decide the sample size before the test, or use a method that is designed for repeated checks, such as a sequential test.
- Testing many metrics at once. At a 0.05 cutoff, each metric with no real effect still has a 5% chance of looking significant. If a report shows 20 metrics, you should expect about one false "significant" result even when the change does nothing.
- Looking at many user segments after the test. A result that is significant only for "mobile users in Germany on weekends" is usually random.

## How to read your reports

When a report shows a result, check four things: the size of the difference, its confidence interval, the p-value, and whether the team set the sample size before the test. A good result has a difference large enough to matter for the business, a confidence interval that does not include zero, and a p-value below your team's cutoff.
