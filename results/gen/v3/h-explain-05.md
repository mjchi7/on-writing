Entropy measures how many ways the tiny parts of a system, such as atoms, can be arranged without changing what you see from the outside. A state that many arrangements can produce has high entropy. A state that only a few arrangements can produce has low entropy. Systems tend to move toward high entropy because there are far more arrangements that produce it.

## An example with coins

Take 4 coins and toss them. Each exact result, such as heads-tails-heads-heads, is one **microstate**. The summary that you see, such as "3 heads", is the **macrostate**.

| Macrostate | Number of microstates |
|---|---|
| 4 heads | 1 |
| 3 heads | 4 |
| 2 heads | 6 |
| 1 head | 4 |
| 0 heads | 1 |

"2 heads" has the most microstates, so it has the highest entropy. It is also the result you get most often.

Now take 100 coins. Only 1 arrangement gives 100 heads. About 10^29 arrangements give exactly 50 heads. So when you toss 100 coins, you almost always get close to 50 heads. No force pushes the coins toward 50/50. That result simply has far more ways to happen.

A glass of water has about 10^25 molecules, so the numbers are much larger. The high-entropy states outnumber the low-entropy states by so much that the system almost never goes back to a low-entropy state.

## The second law of thermodynamics

The second law says that the total entropy of an isolated system does not decrease over time. An isolated system is one that exchanges no energy or matter with anything outside it. The coin example shows the reason. A system that changes at random will almost always end up in one of the most common kinds of states.

This explains many everyday events:

- A drop of ink in water spreads out. The spread-out state has far more molecular arrangements than the state where all the ink stays in one drop.
- A hot cup of coffee cools to room temperature. The heat spreads into the room and never collects back in the cup on its own.
- A dropped glass breaks into pieces. The pieces do not jump back together.

## Entropy and heat

Physicists also define entropy through heat. When an object at temperature T (in kelvin) takes in heat Q, its entropy rises by Q / T.

This shows why heat flows from hot objects to cold objects. Say 1,000 joules of heat moves from an object at 400 K to an object at 300 K:

- The hot object loses 1,000 / 400 = 2.5 J/K of entropy.
- The cold object gains 1,000 / 300 = 3.33 J/K of entropy.
- The total entropy rises by about 0.83 J/K.

If the heat moved from cold to hot, the total entropy would fall. The second law says that this does not happen on its own.

Ludwig Boltzmann connected the two definitions with the formula S = k ln W. Here S is entropy, W is the number of microstates, and k is a fixed number called Boltzmann's constant.

## Caveats

- Many people describe entropy as "disorder". That word is only a rough guide and can mislead. For example, oil and water separate into two layers, which looks more ordered, but the total entropy still rises. The count of microstates is the exact meaning.
- Entropy can decrease in one place if it increases by more somewhere else. A refrigerator makes its inside colder and lowers the entropy there. It also releases more heat into the kitchen, so the total entropy still rises. Living things build ordered structures in the same way.
- The second law is a statement about probability. A decrease in total entropy is not strictly impossible. For any system you can see, it is so unlikely that it never occurs in practice.
