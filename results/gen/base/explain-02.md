Since you already know moving averages, MACD will click quickly. It's just a clever way of comparing two moving averages to measure momentum.

## The core idea

MACD stands for **Moving Average Convergence Divergence**. It's built from two exponential moving averages (EMAs) of price:

- A **fast** EMA, usually 12 periods
- A **slow** EMA, usually 26 periods

An EMA is like a simple moving average, but it gives more weight to recent prices, so it reacts faster.

## The three pieces

**1. The MACD line**

```
MACD line = 12-period EMA − 26-period EMA
```

This tells you how far apart the two averages are.

- If it's **positive**, the short-term average is above the long-term one, so recent prices are stronger than the longer trend. That's upward momentum.
- If it's **negative**, recent prices are weaker. That's downward momentum.
- The **bigger** the number, the stronger the momentum.

When the two averages move toward each other, they're *converging*. When they spread apart, they're *diverging*. That's where the name comes from.

**2. The signal line**

```
Signal line = 9-period EMA of the MACD line
```

This is a moving average *of the MACD line itself*. It smooths out the MACD and acts as a trigger.

**3. The histogram**

```
Histogram = MACD line − Signal line
```

This is usually drawn as bars around a zero line. It shows whether momentum is speeding up or slowing down.

## How people read it

**Signal line crossovers** (the most common use)
- MACD crosses **above** the signal line → bullish signal
- MACD crosses **below** the signal line → bearish signal

**Zero line crossovers**
- MACD crosses **above zero** → the 12 EMA has crossed above the 26 EMA. This is the same thing as a classic moving average crossover, which you may already know.
- MACD crosses **below zero** → the opposite.

**The histogram**
- Bars getting taller → momentum is increasing in that direction.
- Bars shrinking → momentum is fading, even if the price is still moving the same way. This is often an early warning of a crossover.

**Divergence**
- If price makes a **new high** but MACD makes a **lower high**, the upward move is losing steam. That's called bearish divergence.
- If price makes a **new low** but MACD makes a **higher low**, the selling pressure is weakening. That's bullish divergence.

## A quick example

Say a stock has been flat at $50, then starts rising. The 12 EMA picks up the rise faster than the 26 EMA, so the gap between them grows and the MACD line climbs above zero. If the rally keeps accelerating, the histogram bars grow. When the rally starts to slow, the 12 EMA's lead shrinks, the histogram bars get shorter, and eventually the MACD line dips below its signal line. That crossover suggests the momentum has turned.

## Things to keep in mind

- **It lags.** Everything in MACD is built from moving averages, so it confirms moves after they've started. It won't call exact tops or bottoms.
- **It whipsaws in sideways markets.** When price is choppy and trendless, MACD crosses back and forth constantly, giving lots of false signals.
- **It isn't bounded.** Unlike RSI (which runs 0 to 100), MACD values depend on the stock's price, so you can't compare a MACD of 2.0 on one stock with 2.0 on another.
- **12/26/9 is a convention, not a rule.** Some traders use different settings for shorter or longer time frames.

Most traders use MACD as one input among several, for example to confirm a trend they've spotted some other way, rather than as a stand-alone buy/sell system.
