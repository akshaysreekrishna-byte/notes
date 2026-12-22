---
title: "Creating Pivot Tables in pandas"
description: "How pd.pivot_table() reshapes and aggregates a DataFrame into a two-dimensional summary table."
---

A **pivot table** is a two-dimensional summary table, popularized by spreadsheet tools such as Excel, that reorganizes a flat [DataFrame](../pandas-series-and-dataframes/) across chosen row and column categories and summarizes each cell with an aggregate function. While general split-apply-combine workflows belong to [Grouping and Joining DataFrames](../grouping-and-joining-dataframes/), `pd.pivot_table()` builds a cross-tabulated matrix in one call, making comparisons across two categorical axes immediately readable.

## Parameters of `pd.pivot_table()`

Calling `pd.pivot_table(data, values=..., index=..., columns=..., aggfunc=...)` maps columns of the input DataFrame onto a summary grid:

- **`values`:** specifies the numeric column whose entries are aggregated inside each cell of the output table.
- **`index`:** lists one or more columns whose unique values become the row labels of the summary table.
- **`columns`:** lists one or more columns whose unique values become the column headers across the top.
- **`aggfunc`:** sets the aggregation applied to each group, defaulting to `'mean'` and commonly taking `'sum'`, `'min'`, `'max'`, or `'mean'` (modern pandas prefers `'sum'` over the older `np.sum` callable).

## Worked example: food purchases by weather

Consider a `purchase` DataFrame loaded from `purchase.csv` with columns `Weather`, `Food`, `Price`, and `Number` (for instance, `cold`/`soup`/`8` and `hot`/`chocolate`/`8`). To total the `Number` of items bought for each `Weather` and `Food` pair, specify `index`, `columns`, `values`, and `aggfunc`:

```python
import pandas as pd

table = pd.pivot_table(
    purchase,
    values="Number",
    index=["Weather"],
    columns=["Food"],
    aggfunc="sum",  # modern equivalent of aggfunc=np.sum
)
print(table)
```

In the lecture dataset, `cold`/`icecream` and `cold`/`soup` each sum to `16.0`, every `hot` food sums to `8.0`, and no `cold`/`chocolate` entry exists, so pandas fills that missing combination with `NaN`:

```text
Food     chocolate  icecream  soup
Weather
cold           NaN      16.0  16.0
hot            8.0       8.0   8.0
```
