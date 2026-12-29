---
title: "Working with Missing Values"
description: "Detecting, dropping, and filling missing values in pandas DataFrames using isnull(), dropna(), fillna(), and info()."
---

Real-world datasets are rarely complete because sensor faults, skipped survey questions, and export errors leave empty cells that pandas represents as `NaN` (Not a Number). Unchecked missing entries distort calculations and break machine learning algorithms, while summary methods covered in [pandas Series and DataFrames](../pandas-series-and-dataframes/) often ignore them silently. Auditing and cleaning these gaps before analysis keeps downstream results reliable.

## Detecting and inspecting missing values

Calling `pd.isnull(df).sum()` builds a boolean mask over the DataFrame and sums the `True` counts per column, whereas `df.info()` displays the total row count, non-null count per column, and memory footprint. On the 202-row `WHO_first9cols.csv` dataset from the lecture notes, the three identifier columns contain zero nulls, while `Adult literacy rate (%)` misses 71 entries and `Adolescent fertility rate (%)` misses 25.

```python title="missing_values.py"
import pandas as pd

df = pd.read_csv("WHO_first9cols.csv")
print(pd.isnull(df).sum())
df.info()
```

```text title="Output"
Country                                                  0
CountryID                                                0
Continent                                                0
Adolescent fertility rate (%)                           25
Adult literacy rate (%)                                 71
Gross national income per capita (PPP international $)  24
Net primary school enrolment ratio female (%)           23
Net primary school enrolment ratio male (%)             23
Population (in thousands) total                         13
```

## Dropping versus filling missing entries

After locating nulls, you can either remove incomplete rows with `df.dropna(inplace=True)` or substitute a constant, column mean, or median with `df.fillna(0, inplace=True)`. Reassigning the result directly, such as `df = df.dropna()`, is preferred in modern pandas over `inplace=True` because it avoids ambiguity with Copy-on-Write views.

| Method | Behavior on `WHO_first9cols.csv` | Entries in `df.info()` | Memory usage |
|---|---|---|---|
| `df.dropna()` | Deletes every row with any `NaN` (`inplace=True`) | 118 non-null entries | 9.2+ KB |
| `df.fillna(0)` | Replaces every `NaN` with `0` (`inplace=True`) | 202 non-null entries | 14.3+ KB |

:::caution[Common mistake]
Substituting `0` blindly for every missing number. Filling 71 missing `Adult literacy rate (%)` values with `0` retains all 202 rows, yet biases averages downward because zero is treated as an actual literacy score; impute with the column mean or median unless zero is domain-accurate.
:::
