---
title: "Creating Pivot Tables in pandas"
description: "Reshaping and summarizing DataFrames with pd.pivot_table and DataFrame.pivot, handling duplicates, fill values, and margins."
---

A **pivot table** summarizes tabular data from [pandas Series and DataFrames](../pandas-series-and-dataframes/) into a two-dimensional grid where category values form row and column labels and each cell stores an aggregated statistic. Instead of chaining a reshape after manual splits—covered under general aggregations in [Grouping and Joining DataFrames](../grouping-and-joining-dataframes/)—a single pivot call produces cross-tabulated summaries ready for reporting.

## Choosing between pivot and pivot_table

The method `DataFrame.pivot` strictly reshapes data without aggregation, so it raises a `ValueError` if any `(index, columns)` combination appears more than once. In contrast, `pd.pivot_table` handles duplicate index-column pairs by applying an aggregation function to the grouped cell values.

- **Core layout (`values`, `index`, `columns`):** `values` specifies the column to summarize, `index` sets the row grouping keys, and `columns` sets the column grouping keys.
- **Aggregation (`aggfunc`):** `aggfunc` defines how duplicate entries combine, defaulting to `'mean'` and also accepting `'sum'`, `'count'`, or a list of functions.
- **Missing cells and totals (`fill_value`, `margins`):** `fill_value` replaces `NaN` cells where no records exist for a pair, while `margins=True` appends `All` row and column subtotals computed over the original observations.

## Worked example

Consider a marks table where `(CS, 1)` appears twice and `(IT, 2)` is absent. Calling `pd.pivot_table` averages the duplicate `(CS, 1)` scores, fills the missing `(IT, 2)` cell with `0`, and appends `All` margin means.

```python
import pandas as pd

df = pd.DataFrame({
    "Dept": ["CS", "CS", "IT", "CS"],
    "Year": [1, 2, 1, 1],
    "Marks": [80, 89, 65, 86],
})

table = pd.pivot_table(
    df,
    values="Marks",
    index="Dept",
    columns="Year",
    aggfunc="mean",
    fill_value=0,
    margins=True,
)
print(table)
```

```text
Year     1     2   All
Dept                  
CS    83.0  89.0  85.0
IT    65.0   0.0  65.0
All   77.0  89.0  80.0
```
