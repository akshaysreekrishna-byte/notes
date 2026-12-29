---
title: "Creating Pivot Tables in pandas"
description: "How pd.pivot_table() summarizes DataFrames into two-dimensional aggregate tables."
---

A **pivot table** rearranges tabular data into a two-dimensional summary grid, grouping rows by one key and spreading another key across columns. Spreadsheets popularized this layout, and pandas provides `pd.pivot_table()` to compute multi-dimensional summaries directly on a `DataFrame`. For general split-apply-combine aggregations without reshaping into a grid, see [Grouping and Joining DataFrames](../grouping-and-joining-dataframes/).

:::note[Definition]
`pd.pivot_table()` builds a spreadsheet-style summary table by grouping records along `index` (rows) and `columns`, then reducing each cell with `aggfunc`.
:::

## Parameters of `pd.pivot_table()`

The function takes a `DataFrame` and four core arguments that determine row labels, column headers, aggregated values, and the reduction rule.

| Parameter | Role in summary | Example value |
|---|---|---|
| `values` | Numeric column to aggregate | `'Number'` |
| `index` | Column(s) forming row groups | `['Weather']` |
| `columns` | Column(s) forming column headers | `['Food']` |
| `aggfunc` | Aggregation function (`'sum'`, `'mean'`, `'min'`, `'max'`) | `'sum'` or `np.sum` |

By default, `aggfunc` is `'mean'`. Modern pandas recommends string names such as `'sum'` instead of `np.sum` to avoid deprecation warnings.

## Worked example: Weather and Food purchases

Consider the `purchase.csv` dataset with columns `Weather`, `Food`, `Price`, and `Number`, including entries for cold soup, hot soup, cold icecream, and hot chocolate (each with quantity 8). Grouping by `Weather` as rows and `Food` as columns sums the item counts per combination.

```python title="pivot_example.py"
import numpy as np
import pandas as pd

purchase = pd.read_csv("purchase.csv")
summary = pd.pivot_table(
    purchase,
    values="Number",
    index=["Weather"],
    columns=["Food"],
    aggfunc=np.sum,  # or aggfunc="sum" in modern pandas
)
print(summary)
```

```text title="Output"
Food     chocolate  icecream  soup
Weather                           
cold           NaN      16.0  16.0
hot            8.0       8.0   8.0
```

When summed across all rows in `purchase.csv`, `cold` `icecream` and `cold` `soup` total `16.0` each, every `hot` category totals `8.0`, and the missing `cold` `chocolate` pair produces `NaN`.

:::caution[Common mistake]
Assuming `pd.pivot_table()` sums values automatically. Because its default is `aggfunc='mean'`, omitting `aggfunc` computes cell averages instead of totals.
:::
