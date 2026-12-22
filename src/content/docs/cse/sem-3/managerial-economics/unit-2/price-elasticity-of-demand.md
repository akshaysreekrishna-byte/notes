---
title: "Price Elasticity of Demand"
description: "How price elasticity of demand measures buyer responsiveness, the five degrees of elasticity, formulas, and worked numerical problems."
---

The [Law of Demand](../demand-and-law-of-demand/) establishes that when a product's price rises, its quantity demanded falls, holding other factors constant. That rule gives only the direction of change, whereas pricing decisions require knowing how strongly buyers will react. In economics, **elasticity** measures the responsiveness between two variables—how much a dependent variable shifts when an independent variable changes. Price elasticity of demand ($E_p$) measures how sensitive quantity demanded ($Q_d$) is to changes in the good's own price ($P$). Income and cross responsiveness are covered in [Income and Cross Elasticity of Demand](../income-and-cross-elasticity/).

:::note[Definition]
**Price elasticity of demand ($E_p$)** is the ratio of the percentage (or proportionate) change in quantity demanded of a good to the percentage (or proportionate) change in its own price, holding all non-price determinants constant.
:::

## Percentage and proportionate formulas

To compare buyer sensitivity across goods measured in different units such as kilograms, liters, or devices, price elasticity uses unit-free ratios rather than absolute unit differences. When price moves from $P$ to $P_1$ (so $\Delta P = P_1 - P$) and quantity demanded moves from $Q_d$ to $Q_1$ (so $\Delta Q_d = Q_1 - Q_d$), price elasticity is expressed in percentage or proportionate form as:

$$
E_p = \frac{\%\text{ change in quantity demanded}}{\%\text{ change in price}} = \frac{\left(\frac{\Delta Q_d}{Q_d}\right) \times 100}{\left(\frac{\Delta P}{P}\right) \times 100} = \frac{\Delta Q_d}{\Delta P} \times \frac{P}{Q_d}
$$

Because price and quantity demanded move in opposite directions along a normal demand curve, $\Delta Q_d$ and $\Delta P$ carry opposite signs, making the raw ratio negative. Economists conventionally report the magnitude $|E_p|$—or place a minus sign in front of the formula, $E_p = -\frac{\%\Delta Q_d}{\%\Delta P}$—so larger values always represent stronger buyer responsiveness.

## Five degrees of price elasticity

Buyer sensitivity ranges from complete rigidity to infinite responsiveness. Economists divide this spectrum into five standard degrees so businesses can classify products and forecast how a price revision will alter sales volume.

| Degree | Value of $\|E_p\|$ | Percentage response | Demand curve shape | Example |
|---|---|---|---|---|
| Perfectly elastic | $E_p = \infty$ | Negligible price rise drops $Q_d$ to zero | Horizontal line parallel to X-axis | Goods in perfect competition |
| Relatively elastic | $E_p > 1$ | $\%\Delta Q_d$ exceeds $\%\Delta P$ | Gentle downward slope | Electronics, branded goods |
| Relatively unitary | $E_p = 1$ | $\%\Delta Q_d$ equals $\%\Delta P$ | Rectangular hyperbola | Mid-range consumer goods |
| Relatively inelastic | $E_p < 1$ | $\%\Delta Q_d$ is less than $\%\Delta P$ | Steep downward slope | Cooking gas, medicines |
| Perfectly inelastic | $E_p = 0$ | Zero change in $Q_d$ at any price | Vertical line parallel to Y-axis | Salt, life-saving insulin |

At the two extremes, demand either reacts infinitely or does not budge at all. Under **perfectly elastic demand ($E_p = \infty$)**, buyers take any quantity at one prevailing price, and even a tiny price hike drives demand to zero, forming a horizontal curve $DD'$ parallel to the X-axis. Under **perfectly inelastic demand ($E_p = 0$)**, households buy the same quantity even after large price swings—as with table salt, where price increases or decreases leave consumption unchanged—forming a vertical curve $DD'$ parallel to the Y-axis. Between those extremes, **relatively unitary demand ($E_p = 1$)** means a $10\%$ price cut yields a $10\%$ rise in quantity demanded, keeping total expenditure $P \times Q_d$ constant along a rectangular hyperbola. When close substitutes exist, demand is **relatively elastic ($E_p > 1$)**, giving a flatter curve because a $10\%$ price cut triggers more than a $10\%$ jump in quantity. For daily necessities, demand is **relatively inelastic ($E_p < 1$)**, giving a steeper curve because a $10\%$ price cut raises quantity by less than $10\%$.

![Five demand curves illustrating the five degrees of price elasticity](./images/price-elasticity-of-demand-five-degrees-price-elasticity.jpg)

## Calculating price elasticity and revenue impact

To solve numerical problems, compute $\Delta P$ and $\Delta Q_d$ from the initial price $P$ and initial quantity $Q_d$, apply the proportionate formula, and classify the magnitude $|E_p|$. For pricing strategy, cutting price increases total revenue ($TR = P \times Q_d$) only when demand is elastic ($|E_p| > 1$), whereas raising price increases total revenue only when demand is inelastic ($|E_p| < 1$).

### Worked example 1: Elastic demand

A seller cuts a phone case's price from $\text{₹}200$ to $\text{₹}160$, raising demand from $100$ to $140$ units. Find $E_p$ and the revenue effect.

**Step 1.** Find changes: $\Delta P = 160 - 200 = -40$ and $\Delta Q_d = 140 - 100 = +40$.

**Step 2.** Apply the proportionate formula with $P = 200$ and $Q_d = 100$:

$$
E_p = \frac{\Delta Q_d}{\Delta P} \times \frac{P}{Q_d} = \frac{40}{-40} \times \frac{200}{100} = -2
$$

**Step 3.** Since $|E_p| = 2 > 1$, demand is **relatively elastic** ($20\%$ price cut yields $40\%$ demand rise), increasing total revenue from $\text{₹}20{,}000$ to $\text{₹}22{,}400$.

### Worked example 2: Inelastic demand

Cooking oil rises from $\text{₹}100$ to $\text{₹}120$ per liter, reducing demand from $500$ to $475$ liters. Find $E_p$ and interpret it.

**Step 1.** Find changes: $\Delta P = 120 - 100 = +20$ and $\Delta Q_d = 475 - 500 = -25$.

**Step 2.** Substitute $P = 100$ and $Q_d = 500$:

$$
E_p = \frac{-25}{20} \times \frac{100}{500} = -0.25
$$

**Step 3.** Because $|E_p| = 0.25 < 1$, demand is **relatively inelastic** ($20\%$ price hike reduces quantity by $5\%$), raising total revenue from $\text{₹}50{,}000$ to $\text{₹}57{,}000$.

:::caution[Common mistake]
Students often lose marks by placing percentage change in price in the numerator instead of quantity demanded, or by comparing raw differences ($\Delta P$ versus $\Delta Q_d$) instead of percentage changes. Always put quantity change in the numerator, compare proportionate changes, and evaluate $|E_p|$ against $1$ using its magnitude rather than the negative sign.
:::
