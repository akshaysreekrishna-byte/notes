---
title: "Working with Missing Values"
description: "How to detect, drop, and fill missing values in pandas DataFrames."
---

Real-world datasets are rarely clean and often contain missing or faulty entries, represented as `NaN` (Not a Number) or `None` in [pandas Series and DataFrames](../pandas-series-and-dataframes/). Unhandled missing values can skew calculations or cause analysis routines to fail, so you must locate them and decide whether to remove incomplete records or replace the missing entries before computing general summary statistics.

## Detecting, dropping, and filling nulls

To inspect missing entries in a DataFrame `df`, use `pd.isnull(df).sum()` to count `True` (null) values per column and `df.info()` to check non-null row counts and memory usage. Once identified, you can remove every row containing a null with `df.dropna(inplace=True)`, or substitute a constant such as `0` with `df.fillna(0, inplace=True)`—or use a column's mean or median instead of zero. Passing `inplace=True` modifies `df` directly rather than returning a new object.

In the 202-row `WHO_first9cols.csv` dataset, `Country`, `CountryID`, and `Continent` have zero nulls, while `Adult literacy rate (%)` is missing 71 entries and `Population (in thousands) total` is missing 13:

```python
import pandas as pd

df = pd.read_csv("WHO_first9cols.csv")
print(pd.isnull(df).sum())

df_dropped = df.copy()
df_dropped.dropna(inplace=True)
df_dropped.info()  # drops to 118 non-null entries (9.2+ KB)

df_filled = df.copy()
df_filled.fillna(0, inplace=True)
df_filled.info()   # keeps all 202 non-null entries (14.3+ KB)
```

Dropping discards 84 incomplete rows and leaves 118 records, whereas filling with `0` retains all 202 rows at the cost of inserting zeros where measurements were absent.
