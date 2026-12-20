Because a bond's payments are fixed, its price is the only thing that can adjust when interest rates change.

## The core idea

When you buy a typical bond, you're buying a fixed stream of payments: a set coupon (interest) each year, plus the face value back at maturity. Those cash flows don't change no matter what happens to rates in the wider market.

Now suppose rates go up. New bonds are issued paying the new, higher rate. Nobody will pay full price for your old bond paying less when they could buy a new one paying more. So for your bond to find a buyer, its price has to drop until its **effective return (yield)** matches what new bonds are offering.

## A simple example

- You buy a 10-year bond with a $1,000 face value and a 3% coupon, so it pays $30 a year.
- A year later, market rates rise to 5%. New $1,000 bonds now pay $50 a year.
- A buyer comparing the two will only take your $30-a-year bond if they can get it cheaply enough that their overall return works out to roughly 5%.
- So your bond's market price falls below $1,000 (in this case to roughly $860). The buyer gets the $30 coupons *plus* a gain when the bond pays back the full $1,000 at maturity, and together those add up to about a 5% annual return.

The reverse also holds: if rates fall to 1%, your 3% bond becomes more attractive than new bonds, and its price rises above $1,000.

## The math behind it

A bond's price is the **present value** of its future cash flows:

$$
\text{Price} = \sum_{t=1}^{n} \frac{C}{(1+r)^t} + \frac{F}{(1+r)^n}
$$

where *C* is the coupon, *F* is the face value, and *r* is the market interest rate (the discount rate). Since *r* is in the denominator, a higher *r* means each future payment is worth less today, so the price goes down.

## Things that affect how much the price moves

- **Maturity:** Longer-term bonds fall more when rates rise, because more of their payments are far in the future and get discounted more heavily. You're also locked into the below-market rate for longer.
- **Coupon size:** Bonds with lower coupons are more sensitive, because more of their value comes from the distant final payment.
- **Duration:** This is the standard measure that combines these effects. Roughly, a bond with a duration of 7 will lose about 7% of its value for each 1 percentage point rise in rates.

## One thing worth noting

If you hold the bond to maturity and the issuer doesn't default, you still get all the coupons and your full face value back. The price drop matters if you sell early, or if you're looking at the market value of a bond fund. The "loss" is really an opportunity cost: you're stuck earning less than the current market rate.
