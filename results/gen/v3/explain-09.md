Implied volatility (IV) is the size of the future price moves that the market expects for a stock, calculated from the current prices of its options. IV often drops right after an earnings report, because the report was the main event that traders expected to cause a large move. Once the report is public, that uncertainty is gone, and option prices fall to reflect smaller expected moves.

## What implied volatility measures

An option gives its buyer the right to buy (a call) or sell (a put) a stock at a set price before a set date. An option is worth more when the stock is likely to make large moves, because a large move gives the option a better chance to pay off.

Pricing models, such as the Black-Scholes model, take these inputs: the stock price, the strike price, the time to expiry, the interest rate, and volatility. The first four are known. Volatility is the only one that nobody can observe directly. So traders run the model in reverse. They take the option's market price and solve for the volatility that produces that price. The result is the implied volatility.

IV is quoted as a yearly percentage. A rough rule converts it to an expected move over a shorter period:

```
expected 1-standard-deviation move ≈ stock price × IV × √(days / 365)
```

Example: a $100 stock with an IV of 32% has an expected move over 30 days of about 100 × 0.32 × √(30/365) ≈ $9.17. The market prices options as if the stock will stay within about ±$9 in roughly two out of three cases.

## Why IV drops after earnings

Before an earnings report, nobody knows whether the results will be good or bad. Stocks often move 5% to 10% in one day after a report. Option buyers pay more for this chance, so option prices rise and IV rises with them. For the option that expires just after the report, IV can be much higher than usual, for example 80% instead of 30%.

After the report, the company has released the numbers and the stock has made its move. The next few weeks usually hold no event of the same size. Traders lower their expectations for future moves, so option prices fall and IV drops back toward its normal level. Traders call this the "IV crush." It often happens at the market open right after the report.

## What this means for a trade

A worked example shows the effect. A stock trades at $100 the day before earnings. A $100 call that expires in one week costs $6, with an IV of 80%.

- The report comes out and the stock rises to $104.
- IV falls to 30%.
- The call is now worth about $4.70: roughly $4 of value from the stock being above $100, plus a little time value at the lower IV.

The buyer predicted the direction correctly and still lost $1.30 per share, because the drop in IV removed more value than the stock move added. The stock had to move more than about 6% for the call to make money, and the option price already included a move of that size.

The seller of the same option gains from the IV drop. But the seller has a large loss if the stock moves more than the market expected. For example, a 15% move would cost the seller far more than the $6 premium collected.

Caveats:

- IV does not always drop after earnings. If the report causes new uncertainty, for example a lowered forecast or a surprise change of CEO, IV can stay high.
- The drop is largest for options with near expiry dates. Options that expire months later contain many other days besides earnings day, so their IV changes less.
- The numbers above are simplified examples. Real option prices depend on the exact strike, expiry, and market conditions.
