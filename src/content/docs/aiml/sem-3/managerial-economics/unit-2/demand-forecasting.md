---
title: "Demand Forecasting Methods"
description: "How firms estimate future product demand using survey, moving average, expert opinion, Delphi, and market test methods."
---

A business cannot wait for customer orders to arrive before buying raw materials, hiring workers, or scheduling machines. Managers must estimate future sales ahead of time so production and inventory match expected demand. That forward-looking estimate is demand forecasting.

:::note[Definition]
**Demand forecasting** is the systematic prediction of the future quantity demanded of a product or service over a specific period under expected market conditions.
:::

Accurate forecasts guide production scheduling, procurement, staffing, and pricing. Underestimating demand causes stockouts and lost sales; overestimating demand locks cash into unsold inventory and storage costs. While [Determinants of Demand](../determinants-of-demand/) identify what drives buyer interest and [Price Elasticity of Demand](../price-elasticity-of-demand/) measures price responsiveness, forecasting turns market evidence into concrete volume targets.

## Qualitative and field forecasting methods

When a firm launches a new product or lacks historical sales data, statistical formulas cannot help. Managers collect primary evidence directly from buyers, domain specialists, or test markets.

### Survey and interview method

In the survey or interview method, investigators ask prospective customers how much they plan to buy in a coming period at stated prices. Firms either question every large industrial buyer in a complete census or sample household consumers using questionnaires or personal interviews. This captures buying intentions directly, though respondents often overstate what they will purchase when real payment arrives.

### Expert opinion method

The expert opinion method (also called the expert service method) gathers estimates from experienced insiders such as sales managers, dealers, wholesalers, or industry consultants. Because these specialists track orders and competitor moves daily, they deliver quick, low-cost forecasts when historical records are absent. Its main drawback is social bias: in open meetings, dominant speakers can pull the group toward a flawed consensus.

### Market test method

In the market test method, a firm sells a new product in a small, representative city or retail channel for a trial period before a full launch. Managers record actual purchases made with real money rather than hypothetical answers, making this method reliable for new consumer goods. However, market tests are expensive, slow, and reveal new products to competitors early.

## Delphi technique

The Delphi technique removes groupthink from expert panels by keeping every participant anonymous. An **administrator** defines the forecasting question, identifies the expert population, and organizes distinct respondent groups.

```mermaid
flowchart LR
    A["Administrator selects experts"] --> B["Round 1 anonymous estimates"]
    B --> C["Administrator summarizes range"]
    C --> D{"Consensus reached?"}
    D -->|"No"| E["Experts revise anonymously"]
    E --> C
    D -->|"Yes"| F["Final forecast"]
```

Because panelists never meet and do not know who else belongs to their group, nobody can pressure peers or manipulate the outcome. The administrator collects each round of written estimates, circulates an anonymized summary of the middle range and reasoning, and invites revisions until forecasts converge.

## Moving average method

For established products with steady sales records, firms use quantitative time-series methods. The **moving average method** smooths short-term fluctuations by averaging actual demand from only the most recent fixed number of periods, dropping the oldest period as the window advances.

### Worked example: two-month moving average

A firm records monthly unit sales from May to September: May = $420$, June = $480$, July = $520$, August = $540$, and September = $600$. Find the two-month moving average forecasts for August and October.

**Step 1.** Forecast August using the average of June and July, ignoring May:

$$
\hat{Q}_{\text{Aug}} = \frac{480 + 520}{2} = 500\text{ units}
$$

**Step 2.** Advance the window to July and August (dropping June) to forecast September:

$$
\hat{Q}_{\text{Sep}} = \frac{520 + 540}{2} = 530\text{ units}
$$

**Step 3.** Advance again to August and September (dropping July) to forecast October:

$$
\hat{Q}_{\text{Oct}} = \frac{540 + 600}{2} = 570\text{ units}
$$

**Answer:** The forecast is $500$ units for August and $570$ units for October. Dropping older months as the window shifts is what makes the average move.

## Choosing the right forecasting method

Managers select a forecasting method according to product maturity, data availability, and budget.

| Method | Evidence used | Best suited for | Key limitation |
|---|---|---|---|
| Survey / interview | Direct buyer questionnaires | Industrial goods and near-term plans | Stated intent differs from actual buying |
| Moving average | Recent historical sales | Established products with steady demand | Lags behind sudden shifts or new launches |
| Expert opinion | Estimates from dealers and managers | Quick forecasts lacking sales records | Open meetings invite dominant-voice bias |
| Delphi technique | Anonymous multi-round expert panels | Long-range or uncertain forecasts | Requires multiple rounds and coordination |
| Market test | Live trial sales in a sample area | New consumer goods before full launch | Costly, slow, and visible to rivals |

:::caution[Common mistake]
Do not confuse the **expert opinion method** with the **Delphi technique**: ordinary expert panels discuss openly, whereas the Delphi technique keeps panelists anonymous under an administrator to prevent manipulation. In **moving average** problems, never average all earlier months from the start—always drop older months (such as May when forecasting August from June and July).
:::
