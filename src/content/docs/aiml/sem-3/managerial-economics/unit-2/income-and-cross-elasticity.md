---
title: "Income and Cross Elasticity of Demand"
description: "Formulas, five degrees, sign conventions, curve shapes, and worked calculations for income elasticity and cross elasticity of demand."
---

While [Price Elasticity of Demand](../price-elasticity-of-demand/) measures responsiveness to a good's own price, sales also shift when household earnings change or when competing and paired goods are repriced. [Types of Demand](../types-of-demand/) introduces income demand and cross demand qualitatively; income elasticity ($E_y$) and cross elasticity ($E_c$) quantify those shifts so firms can forecast revenue across income brackets and rival price changes.

## Income elasticity of demand

Income elasticity of demand measures how strongly quantity demanded responds to a change in consumer income, holding own price and other factors constant. Managers use $E_y$ to identify products that expand fastest during growth and products that lose buyers as incomes rise.

$$
E_y = \frac{\%\text{ change in } Q_d}{\%\text{ change in } Y} = \frac{\Delta Q_d}{\Delta Y} \times \frac{Y}{Q_d}
$$

Here $Y$ and $Q_d$ are initial income and quantity demanded, while $\Delta Y$ and $\Delta Q_d$ are their changes.

:::note[Definition]
**Income elasticity of demand ($E_y$)** is the ratio of the proportionate change in quantity demanded of a good to the proportionate change in consumer income, ceteris paribus.
:::

### Normal goods, inferior goods, and curve slope

The sign of $E_y$ separates normal goods from inferior goods and determines the slope of the income-demand curve (with income $Y$ on the vertical axis and $Q_d$ on the horizontal axis). For **normal goods**, higher income increases demand, so $\Delta Q_d$ and $\Delta Y$ share the same sign, giving $E_y > 0$ and an **upward-sloping** income-demand curve. Normal goods split into necessities ($0 < E_y < 1$), whose spending grows slower than income, and luxuries ($E_y > 1$), whose spending grows faster than income.

For **inferior goods**, higher income pushes buyers toward better substitutes, such as switching from coarse grain to basmati rice. Because demand falls as income rises, $E_y < 0$ and the income-demand curve slopes downward.

### Five degrees of income elasticity

For normal goods, the magnitude of $E_y$ takes five standard degrees.

- **Perfectly elastic ($E_y = \infty$):** A negligible income change triggers an indefinitely large demand change, shown by a horizontal curve parallel to the quantity axis.
- **Relatively elastic ($E_y > 1$):** Demand changes by a larger percentage than income, typical of luxury goods like air travel.
- **Relatively unitary ($E_y = 1$):** Demand changes by the exact same percentage as income, such as a $10\%$ rise in both.
- **Relatively inelastic ($E_y < 1$):** Demand changes by a smaller percentage than income, typical of necessities like staple groceries.
- **Perfectly inelastic ($E_y = 0$):** Any income change leaves demand unchanged, shown by a vertical curve parallel to the income axis, as with table salt.

### Worked example: calculating income elasticity

A household's monthly income rises from ₹20,000 to ₹25,000, and restaurant visits increase from 4 to 6 per month.

1. Changes: $\Delta Y = 25000 - 20000 = \text{₹}5000$ and $\Delta Q_d = 6 - 4 = 2$.
2. Percentages: $\%\Delta Y = \frac{5000}{20000} \times 100 = 25\%$ and $\%\Delta Q_d = \frac{2}{4} \times 100 = 50\%$.
3. Ratio: $E_y = \frac{+50\%}{+25\%} = +2.0$.

Because $E_y = +2.0 > 1$, restaurant meals are a normal, relatively income-elastic (luxury) good.

## Cross elasticity of demand

Cross elasticity of demand measures the responsiveness of quantity demanded of good $A$ to a change in the price of a related good $B$, holding $A$'s own price and income constant. Firms use $E_c$ to anticipate how a rival's discount or a partner's price hike alters sales.

$$
E_c = \frac{\%\text{ change in } Q_{d,A}}{\%\text{ change in } P_B} = \frac{\Delta Q_{d,A}}{\Delta P_B} \times \frac{P_B}{Q_{d,A}}
$$

### Substitutes, complements, and unrelated goods

The sign of $E_c$ identifies how goods $A$ and $B$ relate and fixes the slope when plotting $P_B$ on the vertical axis against $Q_{d,A}$ on the horizontal axis.

| Relationship | Sign of $E_c$ | Curve slope | Economic mechanism and example |
|---|---|---|---|
| Substitutes | Positive ($E_c > 0$) | Upward-sloping | Higher price of tea ($B$) shifts buyers to coffee ($A$), raising $Q_{d,A}$ |
| Complements | Negative ($E_c < 0$) | Downward-sloping | Higher price of petrol ($B$) reduces demand for cars ($A$), lowering $Q_{d,A}$ |
| Unrelated goods | Zero ($E_c = 0$) | Vertical | Price change in salt ($B$) leaves laptop demand ($A$) unchanged |

### Five degrees of cross elasticity

The magnitude $|E_c|$ classifies cross-price sensitivity into five degrees.

- **Perfectly elastic ($E_c = \infty$):** A tiny price rise in one homogeneous good shifts all buyers to its rival, giving a horizontal curve parallel to the quantity axis.
- **Relatively elastic ($|E_c| > 1$):** Quantity demanded of $A$ changes by a larger percentage than $P_B$, indicating close substitutes or tightly paired complements.
- **Relatively unitary ($|E_c| = 1$):** Quantity demanded of $A$ changes by the same percentage as $P_B$.
- **Relatively inelastic ($|E_c| < 1$):** Quantity demanded of $A$ changes by a smaller percentage than $P_B$, indicating weak substitution or complementarity.
- **Perfectly inelastic ($E_c = 0$):** Changes in $P_B$ leave demand for $A$ unchanged, giving a vertical curve parallel to the price axis.

### Worked example: calculating cross elasticity

Tea rises from ₹200 to ₹240 per kg, increasing weekly coffee demand from 500 kg to 550 kg.

1. Changes: $\Delta P_{\text{tea}} = 240 - 200 = \text{₹}40$ and $\Delta Q_{d,\text{coffee}} = 550 - 500 = 50\text{ kg}$.
2. Percentages: $\%\Delta P_{\text{tea}} = \frac{40}{200} \times 100 = 20\%$ and $\%\Delta Q_{d,\text{coffee}} = \frac{50}{500} \times 100 = 10\%$.
3. Ratio: $E_c = \frac{+10\%}{+20\%} = +0.5$.

The positive sign confirms tea and coffee are substitutes, and $|E_c| = 0.5 < 1$ shows relatively inelastic cross demand.

:::caution[Common mistake]
Keep the algebraic sign of $E_y$ and $E_c$, and never draw a downward-sloping income-demand curve for normal goods. The sign of $E_y$ separates normal ($+$) from inferior ($-$) goods, the sign of $E_c$ separates substitutes ($+$) from complements ($-$), and a normal good's income-demand curve slopes upward.
:::
