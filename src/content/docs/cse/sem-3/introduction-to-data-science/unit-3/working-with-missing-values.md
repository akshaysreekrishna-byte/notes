---
title: "Working with Missing Values"
description: "How pandas represents, detects, drops, and fills missing values in Series and DataFrames."
---

Real-world datasets frequently contain unrecorded measurements, sensor dropouts, or unmatched merges. Because arithmetic and modeling routines either propagate gaps or raise errors on them, handling missing values is essential before computing [pandas Series and DataFrames](../pandas-series-and-dataframes/) summary statistics or training models.

pandas represents missing data with three sentinel values depending on column type: `np.nan` (`NaN`, IEEE floating-point Not a Number) for numeric columns, Python's `None` in `object` columns (converted to `NaN` in float arrays), and `NaT` (Not a Time) for datetime columns. Standard equality fails because `np.nan == np.nan` evaluates to `False`, so `isna()` and `notna()` return boolean masks locating missing or valid entries.

## Detecting, dropping, and filling missing values

Once detected, missing entries are removed with `dropna()` or imputed with `fillna()`, `ffill()`, `bfill()`, or `interpolate()`. In `dropna()`, `axis=0` drops rows and `axis=1` drops columns, `how="any"` removes an axis with at least one gap while `how="all"` requires every entry to be missing, and `thresh=k` keeps axes holding at least $k$ non-null entries. For imputation, `fillna()` inserts a constant or a column `mean()` or `median()`, `ffill()` and `bfill()` propagate adjacent values forward or backward, and `interpolate()` estimates gaps linearly between neighbors.

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "temp": [20.0, np.nan, 24.0, 31.0],
    "day": pd.to_datetime(["2025-01-01", "2025-01-02", None, "2025-01-04"]),
})
print(df.isna().sum())                                  # temp: 1, day: 1
print(df.dropna(axis=0, thresh=2).index.tolist())       # [0, 3]
print(df["temp"].fillna(0.0).tolist())                  # [20.0, 0.0, 24.0, 31.0]
print(df["temp"].fillna(df["temp"].median()).tolist())  # [20.0, 24.0, 24.0, 31.0]
print(df["temp"].ffill().tolist())                      # [20.0, 20.0, 24.0, 31.0]
print(df["temp"].bfill().tolist())                      # [20.0, 24.0, 24.0, 31.0]
print(df["temp"].interpolate().tolist())                # [20.0, 22.0, 24.0, 31.0]
```
