A p-value tells you how surprising your A/B test result would be if the change had no real effect. More precisely, it is the probability of seeing a difference at least as large as the one you measured, assuming that the two versions actually perform the same. A small p-value means that random chance alone would rarely produce a difference that large.

## A worked example

You test a new checkout button.

- Version A (old button): 10,000 visitors, 500 purchases, conversion rate 5.0%.
- Version B (new button): 10,000 visitors, 560 purchases, conversion rate 5.6%.

B looks 0.6 percentage points better. But even two identical buttons would never get exactly the same number of purchases, because each visitor's choice has some randomness.

The test asks this question: if A and B truly convert at the same rate, how often would random variation give a gap of 0.6 points or more? For these numbers, the answer is about 6% of the time. So the p-value is about 0.06.

Most teams use a cutoff of 0.05. A result with a p-value below 0.05 is called "statistically significant." Here 0.06 is just above the cutoff, so the report would say the result is not significant. The data is weak evidence for B, but chance could plausibly explain it.

## What a p-value does not mean

People often read p-values in ways that are not correct. These mistakes are common in A/B test reports:

- A p-value of 0.06 does not mean "there is a 6% chance that B is no better than A." The p-value assumes that there is no difference and then asks how unusual the data is. It does not give the probability that the hypothesis is true.
- A p-value of 0.06 does not prove that B has no effect. It means that this test did not collect enough evidence. A larger test might show a clear effect.
- A small p-value does not mean the effect is large. With millions of visitors, a 0.01-point improvement can have a p-value of 0.001. That result is real but may be too small to matter to the business.
- A p-value says nothing about whether the test was set up correctly. A bug in how users were split between versions can produce a small p-value for a false result.

## Practical advice for reading your reports

- Look at the size of the effect and its confidence interval, along with the p-value. A confidence interval gives a range of plausible effects, for example "B improves conversion by between −0.05 and +1.25 points." That range tells you more than one number.
- Decide the test length and sample size before the test starts. If you check the p-value every day and stop as soon as it drops below 0.05, you will declare many false winners. This mistake is called "peeking."
- Be careful when one test measures many metrics. At a 0.05 cutoff, about 1 in 20 metrics will look significant by chance even when nothing changed. If a report shows 20 metrics and one is significant, that one result is weak evidence.
- The 0.05 cutoff is a convention that teams agree on. A result at 0.049 and a result at 0.051 carry almost the same evidence.
