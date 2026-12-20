## The plain-English definition

A **p-value** answers this question:

> *If there were actually no difference between A and B, how likely is it that we'd see a difference at least as big as the one we observed, just from random chance?*

So if your A/B test report says variant B's conversion rate is higher with **p = 0.03**, that means: if B truly had no effect, there would only be about a 3% chance of seeing a lift this large (or larger) from random noise alone.

A small p-value suggests the result is hard to explain by chance, so you have some evidence of a real difference. A large p-value means the result is quite consistent with random noise.

## How it's typically used

Most teams pick a threshold in advance, usually **0.05**:

- **p < 0.05** → "statistically significant." Treat the difference as likely real.
- **p ≥ 0.05** → "not significant." You don't have strong enough evidence to conclude there's a difference.

The 0.05 cutoff is a convention, not a law of nature. It means you accept roughly a 1-in-20 chance of declaring a winner when there actually is no difference (a *false positive*).

## Common misreadings to avoid

These come up constantly in A/B test discussions:

1. **"p = 0.03 means there's a 97% chance B is better."** Not quite. The p-value assumes no real difference and asks how surprising your data is. It isn't the probability that your hypothesis is true.

2. **"p = 0.20 means there's no difference."** No, it means you *didn't find enough evidence* of one. The test may just be too small (underpowered) to detect a real but modest effect.

3. **"A smaller p-value means a bigger effect."** No. With enough traffic, a tiny, meaningless lift (like +0.01%) can have a very small p-value. Always look at the **effect size** and **confidence interval** alongside the p-value. Ask: "Is this difference big enough to matter to the business?"

4. **"Significant means important."** Statistical significance and practical significance are different things.

## Pitfalls specific to A/B testing

- **Peeking.** If you check results every day and stop the test the moment p dips below 0.05, your false-positive rate goes way above 5%. P-values naturally bounce around early on. Decide on sample size or duration up front, or use a method designed for continuous monitoring (sequential testing, which many experimentation platforms offer).
- **Testing many metrics.** If you look at 20 metrics, you'd expect about one to come up "significant" at p < 0.05 purely by chance. Pick a primary metric in advance and treat the rest as exploratory, or apply a correction.
- **Many variants.** Same problem: more comparisons, more chances for a fluke.

## A practical way to read your reports

When you see a result, look at three things together:

1. **The estimated lift** (e.g., +2.1% conversion): is it big enough to care about?
2. **The confidence interval** (e.g., +0.3% to +3.9%): what's the plausible range of the true effect? If it includes zero or values too small to matter, be cautious.
3. **The p-value:** how confident can we be that this isn't just noise?

A good result is one with a meaningful lift, a confidence interval that stays clearly in positive territory, and a p-value below the threshold you committed to before the test started.
