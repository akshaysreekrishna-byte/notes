---
title: "pandas Series and DataFrames"
description: "How pandas Series and DataFrames represent labeled 1D and 2D data, support creation and loc/iloc indexing, and produce summary statistics."
---

While [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/) provide fast, homogeneous numerical storage indexed only by integer position, real tabular datasets mix data types across columns and attach meaningful labels to rows and observations. The `pandas` library builds on NumPy to provide labeled, alignment-aware containers: `Series` for one-dimensional data and `DataFrame` for two-dimensional tables.

:::note[Definition]
A **Series** is a one-dimensional labeled array that pairs a sequence of values with an `Index` of axis labels. A **DataFrame** is a two-dimensional, size-mutable table with labeled rows and labeled columns, where each column is a `Series` sharing the row index.
:::

## Understanding pandas Series

A `Series` stores its underlying data array in `.values` and its label sequence in `.index`. You can construct a `Series` from a Python list, a NumPy array, or a Python dictionary. Lists and NumPy arrays receive a default integer index (`0` to `n - 1`) unless you pass an explicit `index`, whereas a dictionary uses its keys directly as the index labels.

```python
import numpy as np
import pandas as pd

s_list = pd.Series([85, 90, 78], index=["Alice", "Bob", "Cara"])
s_arr = pd.Series(np.array([10, 20, 30]))
s_dict = pd.Series({"Bob": 5, "Alice": 3})

print(s_list.index)   # Index(['Alice', 'Bob', 'Cara'], dtype='object')
print(s_list.values)  # array([85, 90, 78])

scaled = s_list * 1.1       # vectorized: Alice 93.5, Bob 99.0, Cara 85.8
total = s_list + s_dict     # index-aligned: Alice 88.0, Bob 95.0, Cara NaN
```

Arithmetic on a `Series` is **vectorized**, meaning scalar operations like `s_list * 1.1` apply to every element without writing a Python loop. Binary operations between two `Series` perform **index alignment**: pandas matches elements by label rather than by position, even if the labels appear in a different order (`"Bob"` before `"Alice"` in `s_dict`). Because `"Cara"` exists in `s_list` but not in `s_dict`, pandas inserts `NaN` (not a number) for `"Cara"` and promotes the result to floating-point type; techniques for handling those missing entries are covered in [Working with Missing Values](../working-with-missing-values/).

## Creating pandas DataFrames

A `DataFrame` organizes observations as rows and variables as named columns. You can build a `DataFrame` from four common structures depending on how your raw data arrives:

- **Dictionary of lists:** each key names a column and each equal-length list supplies that column's values.
- **List of dictionaries:** each dictionary represents one row, with shared keys forming columns and absent keys becoming `NaN`.
- **2D NumPy array:** supplies the rectangular values, which you pair with `columns` and optional `index` arguments.
- **Dictionary of `Series`:** aligns each `Series` by its index labels to form columns, inserting `NaN` where a label is missing from one `Series`.

```python
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Cara", "Dan"],
    "dept": ["CS", "EC", "CS", "CS"],
    "score": [80, 90, 70, 80]
}, index=["s1", "s2", "s3", "s4"])

from_rows = pd.DataFrame([{"dept": "CS", "score": 80}, {"dept": "EC", "score": 90}])
from_np = pd.DataFrame(np.array([[1, 2], [3, 4]]), columns=["A", "B"])
from_series = pd.DataFrame({"mid": s_list, "bonus": s_dict})
```

To extract subsets of rows and columns, pandas separates label-based lookup (`.loc`) from position-based lookup (`.iloc`). Both accept `[rows, columns]`, a single label or integer, a slice, or a list of selectors.

| Accessor | Lookup basis | Slice stop bound | Example on `df` |
|---|---|---|---|
| `.loc` | Explicit row and column labels | Inclusive of the stop label | `df.loc["s1":"s2", ["name", "score"]]` |
| `.iloc` | Zero-based integer positions | Exclusive of the stop position | `df.iloc[0:2, [0, 2]]` |

## Describing pandas DataFrames

Before analyzing or transforming a table, you check its dimensions, column types, and summary distributions. Attributes inspect stored metadata directly without parentheses, while methods compute previews or summary statistics across columns.

- **`shape`, `columns`, and `dtypes`:** `df.shape` returns `(rows, columns)`, `df.columns` returns the column labels, and `df.dtypes` lists each column's storage type.
- **`head(n)` and `tail(n)`:** return the first or last `n` rows (`5` by default) to verify column values visually.
- **`info()` and `describe()`:** `df.info()` prints column names, non-null counts, data types, and memory usage, whereas `df.describe()` reports count, mean, standard deviation, minimum, quartiles, and maximum for numeric columns.
- **`mean()`, `median()`, `std()`, and `value_counts()`:** compute the arithmetic average, outlier-resistant middle value, sample standard deviation (`ddof=1`), and frequency table of unique categorical values.

### Worked example: summarizing student scores

Applying these inspection tools to `df` gives concrete diagnostics before any modeling begins.

```python
print(df.shape)                  # (4, 3)
print(df["score"].mean())        # 80.0
print(df["score"].median())      # 80.0
print(round(df["score"].std(), 3))  # 8.165
print(df["dept"].value_counts()) # CS -> 3, EC -> 1
```

Here, `df.shape` confirms 4 rows and 3 columns. The mean score is $(80 + 90 + 70 + 80) / 4 = 80.0$, the median of the sorted scores `[70, 80, 80, 90]` is $(80 + 80) / 2 = 80.0$, and the sample standard deviation uses $N - 1 = 3$ in the denominator: $\sqrt{(0^2 + 10^2 + (-10)^2 + 0^2)/3} = \sqrt{200/3} \approx 8.165$. Calling `value_counts()` on `dept` shows `CS` with count `3` and `EC` with count `1`. For specialized workflows built on `DataFrame` objects, see [Reading and Querying Quandl Data](../reading-quandl-data/), [Grouping and Joining DataFrames](../grouping-and-joining-dataframes/), [Creating Pivot Tables in pandas](../pandas-pivot-tables/), and [Dealing with Dates in pandas](../dealing-with-dates/).

:::caution[Common mistake]
Using `df.loc[0:2]` when a `DataFrame` has the default integer index `0, 1, 2, 3`. Because `.loc` slices **inclusively** on labels while `.iloc` slices **exclusively** on positions, `df.loc[0:2]` returns **3** rows (`0`, `1`, and `2`), whereas `df.iloc[0:2]` returns **2** rows (`0` and `1`). Similarly, remember that `Series.std()` defaults to sample standard deviation (`ddof=1`), unlike `np.std()` (`ddof=0`).
:::
