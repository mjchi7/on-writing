## What implied volatility is

**Implied volatility (IV)** is the market's forecast of how much a stock's price will move over the life of an option, backed out from the option's current price.

Here's the logic. An option pricing model (like Black-Scholes) takes several inputs: the stock price, strike price, time to expiration, interest rates, and volatility. All of these are known *except* future volatility. But the option's market price *is* known. So you run the model in reverse: "What volatility number would make the model output today's option price?" That number is the implied volatility.

Some key points:

- **It's expressed as an annualized percentage.** An IV of 40% roughly means the market expects the stock to move within about ±40% over a year (one standard deviation), or about ±40%/√252 ≈ ±2.5% on a typical day.
- **Higher IV = more expensive options.** If big moves are expected, the right to buy or sell at a fixed price is worth more.
- **It's forward-looking.** Unlike *historical* volatility, which measures how much the stock actually moved in the past, IV reflects what traders expect and are willing to pay for.

## Why IV drops after earnings ("IV crush")

Before an earnings report, there's a known event with an uncertain outcome. The stock might jump 10% or fall 10%, and nobody knows which. Traders bid up option prices to buy protection or to speculate on the move, so IV rises in the days leading up to the announcement.

Once the report comes out, that specific uncertainty is resolved. Whatever the news was, it's now public and priced into the stock. The remaining expected volatility goes back to "normal day" levels, so IV collapses, often sharply, the very next morning. This is called **IV crush**.

A simple way to see it: before earnings, the option price contains a premium for one very big expected move. After earnings, that move has happened (or not), and the premium for it vanishes.

## Why this matters for trading

IV crush catches a lot of people off guard:

- **Buying options before earnings can lose money even if you're right on direction.** Suppose you buy calls, the stock rises 3%, but the market had priced in a 7% move. The drop in IV can outweigh the gain from the price move, and your calls lose value.
- **Sellers often benefit.** Strategies that sell options before earnings (like straddles, strangles, or iron condors) are effectively betting the actual move will be smaller than the implied one, collecting the inflated premium as IV falls. The risk is that a surprisingly large move blows through their range.
- **The "expected move" is visible.** You can estimate how much the market expects the stock to move on earnings from the price of the at-the-money straddle for the nearest expiration. Comparing that to the stock's historical earnings moves is a common way traders judge whether options look cheap or expensive.

## Summary

Implied volatility is the market's expectation of future price movement, inferred from option prices. It rises before earnings because a big, uncertain event is coming, and it falls right after because that uncertainty has been resolved, so the extra premium in option prices disappears.
