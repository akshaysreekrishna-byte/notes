---
title: "Consumer Behavior and Concept of Equilibrium"
description: "How diminishing marginal utility leads to consumer equilibrium, how demand and supply determine market equilibrium, and how prices adjust to shortages, surpluses, and shifts."
---

Economic decisions settle into a stable outcome only when neither buyers nor sellers gain from changing their plan. That resting point is called **equilibrium**, and Unit II examines it at two levels: inside an individual buyer's budget as **consumer equilibrium**, and across the marketplace as **market equilibrium**, where the [Law of Demand](../demand-and-law-of-demand/) meets the [Law of Supply](../law-of-supply/).

:::note[Definition]
**Equilibrium** is a state of balance in which opposing economic forces offset each other, so no buyer or seller has an incentive to alter quantity purchased, quantity offered, or price unless an external factor changes.
:::

## Consumer behavior and diminishing marginal utility

A rational consumer buys a good because it yields satisfaction, called **utility**. **Total utility** ($TU$) is the overall satisfaction from consuming a given quantity, while **marginal utility** ($MU$) is the extra satisfaction added by one more unit. As consumption continues without interruption in a single sitting, each identical unit satisfies a less urgent want, so $MU$ declines. This is the **Law of Diminishing Marginal Utility**.

Consider eating fresh apples one after another in one sitting. Marginal satisfaction follows a predictable path from peak desire down to refusal:

| Apple consumed | Marginal utility ($MU$) | Total utility ($TU$) | Consumer state |
|---|---|---|---|
| 1st apple | 100% satisfaction (maximum $MU$) | Rises sharply | Strong desire satisfied |
| 2nd apple | Positive, but noticeably lower | Rises at a slower rate | Partial satisfaction |
| 3rd apple | Zero satisfaction ($MU = 0$) | Reaches maximum | Point of satiety |
| 4th apple | Negative ($MU < 0$, disutility) | Falls | Refusal or discomfort |

A consumer does not eat up to the point of satiety when the apple has a positive price. Every unit costs money, so the buyer compares the marginal utility of the good in rupee terms ($MU_x$) against its market price ($P_x$). If $MU_x > P_x$, the satisfaction gained from an extra unit exceeds the rupee spent, so the consumer buys more and $MU_x$ falls. If $MU_x < P_x$, the last unit costs more than the satisfaction it delivers, so the consumer buys less and $MU_x$ rises. **Consumer equilibrium** for a single good occurs when $MU_x = P_x$ while $MU_x$ is falling, because changing consumption in either direction reduces net satisfaction.

## Market equilibrium and price adjustment

When individual buying plans are summed across all consumers and selling plans across all firms, **market equilibrium** occurs at the price $P^*$ where quantity demanded equals quantity supplied ($Q_d = Q_s$). At this equilibrium price, every unit offered at $P^*$ finds a buyer and every buyer willing to pay $P^*$ obtains the good, leaving an **equilibrium quantity** $Q^*$ with zero unsold stock and zero unfulfilled orders.

![Supply and demand curves intersecting at equilibrium price and quantity with surplus above and shortage below](./images/consumer-and-market-equilibrium-market-equilibrium-curve.jpg)

Any price away from $P^*$ creates an imbalance that pushes the market back toward balance through price competition:

- **Excess supply (surplus):** When the prevailing price sits above $P^*$, sellers supply more units than buyers want ($Q_s > Q_d$). Unsold inventory accumulates, prompting firms to cut prices; as price drops, $Q_d$ expands and $Q_s$ contracts until $Q_d = Q_s$ returns at $P^*$.
- **Excess demand (shortage):** When the prevailing price sits below $P^*$, buyers demand more units than firms offer ($Q_d > Q_s$). Buyers competing for scarce stock bid prices upward; as price rises, $Q_d$ contracts and $Q_s$ expands until $Q_d = Q_s$ returns at $P^*$.

```mermaid
flowchart TD
    A["Market price P"] --> B{"Compare Qd and Qs"}
    B -->|"Qs > Qd"| C["Excess supply (surplus)"]
    B -->|"Qd = Qs"| E["Market equilibrium (P*, Q*)"]
    B -->|"Qd > Qs"| D["Excess demand (shortage)"]
    C --> F["Sellers cut price P"]
    F --> H["Qd rises and Qs falls"]
    H --> B
    D --> G["Buyers bid up price P"]
    G --> I["Qd falls and Qs rises"]
    I --> B
```

Once at equilibrium, $P^*$ and $Q^*$ change only when a non-price factor shifts the entire demand or supply curve. A rightward shift driven by the [determinants of demand](../determinants-of-demand/), such as higher consumer income for a normal good, creates a temporary shortage at the old price and pulls both $P^*$ and $Q^*$ upward, whereas a leftward demand shift lowers both. A rightward shift driven by non-price supply factors in the [Law of Supply](../law-of-supply/), such as better production technology, creates a temporary surplus at the old price, pushing $P^*$ down and $Q^*$ up, whereas a leftward supply shift raises $P^*$ and reduces $Q^*$.

## Solving for market equilibrium

Exam numericals express market demand and supply as linear equations in price $P$, where $Q_d$ has a negative slope in $P$ and $Q_s$ has a positive slope in $P$. Setting $Q_d = Q_s$ isolates the unique equilibrium price $P^*$, which is then substituted back into both equations to verify $Q^*$.

### Worked example: linear demand and supply equations

Suppose the weekly market for wireless mice has quantity demanded $Q_d = 1200 - 15P$ and quantity supplied $Q_s = 200 + 10P$, where $P$ is in $\text{₹}$ and quantities are in units. Find $P^*$, $Q^*$, and the imbalance if the price is fixed at $\text{₹}50$.

**Step 1.** Equate quantity demanded and quantity supplied:
$$1200 - 15P = 200 + 10P$$

**Step 2.** Collect $P$ terms on one side to find the equilibrium price:
$$1200 - 200 = 10P + 15P \implies 1000 = 25P \implies P^* = \text{₹}40$$

**Step 3.** Substitute $P^* = 40$ into both equations to confirm market clearing:
$$Q_d = 1200 - 15(40) = 600 \text{ units}, \qquad Q_s = 200 + 10(40) = 600 \text{ units}$$
Thus, equilibrium price is $\text{₹}40$ and equilibrium quantity is $600$ units.

**Step 4.** Evaluate $P = \text{₹}50$: at this higher price, $Q_d = 1200 - 15(50) = 450$ units while $Q_s = 200 + 10(50) = 700$ units. Because $Q_s > Q_d$, there is a surplus of $700 - 450 = 250$ units, which forces sellers to lower the price back toward $\text{₹}40$.

:::caution[Common mistake]
Students frequently lose marks in two places: first, claiming consumer equilibrium occurs at $MU = 0$ (the point of satiety, which applies only to a free good) instead of $MU_x = P_x$; second, confusing a movement along $DD'$ or $SS'$ during a surplus or shortage adjustment with a shift of the curves caused by non-price factors.
:::
