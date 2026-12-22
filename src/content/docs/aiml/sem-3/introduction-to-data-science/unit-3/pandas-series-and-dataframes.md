---
title: "pandas Series and DataFrames"
description: "Creating, inspecting, and summarizing two-dimensional DataFrames and one-dimensional Series in pandas."
---

While NumPy arrays require every element to share a single data type, real-world tabular datasets mix text labels, integers, and floating-point measurements. The `pandas` library solves this by organizing structured data into labeled axes that support heterogeneous column types. Once a table is loaded into pandas, it serves as the foundation for [Reading and Querying Quandl Data](../reading-quandl-data/), [Grouping and Joining DataFrames](../grouping-and-joining-dataframes/), [Working with Missing Values](../working-with-missing-values/), [Creating Pivot Tables in pandas](../pandas-pivot-tables/), and [Dealing with Dates in pandas](../dealing-with-dates/).

:::note[Definition]
A **DataFrame** is a two-dimensional, size-mutable tabular data structure with labeled rows and columns whose columns can hold different data types, whereas a **Series** is a one-dimensional labeled array holding data of a single column or sequence.
:::

## Creating pandas DataFrames

You construct a `DataFrame` with `pd.DataFrame()` depending on how raw records arrive in Python. Calling `pd.DataFrame()` with no arguments produces an empty table ready for incremental assignment, whereas passing a dictionary of equal-length lists maps each key to a column header and aligns rows by position. When records arrive row by row as a list of dictionaries or a list of tuples, pandas aligns keys or positional fields into columns using the `columns` parameter. After building a table, calling `df.head()` returns the first five rows (or `df.head(n)` for the first `n` rows) so you can verify column alignment without printing the entire dataset.

```python
import pandas as pd

empty_df = pd.DataFrame()

dict_of_lists = {
    "Name": ["Vijay", "Sundar", "Satyam", "Indira"],
    "Age": [23, 45, 46, 52],
}
df_cols = pd.DataFrame(dict_of_lists)

list_of_dicts = [
    {"Name": "Vijay", "Age": 23},
    {"Name": "Sundar", "Age": 25},
    {"Name": "Shankar", "Age": 26},
]
df_dicts = pd.DataFrame(list_of_dicts, columns=["Name", "Age"])

list_of_tuples = [("Vijay", 23), ("Sundar", 45), ("Satyam", 46), ("Indira", 52)]
df_tuples = pd.DataFrame(list_of_tuples, columns=["Name", "Age"])
print(df_tuples.head(2))
```

Notice that in `df_tuples`, row index `2` holds `Satyam` and `46`—the values supplied in `list_of_tuples`—rather than `Shankar` from the preceding dictionary list.

## Understanding pandas Series and inspecting tables

Every column extracted from a `DataFrame` is a `Series`, pairing a sequence of values with an explicit index label. You can build a standalone `Series` from a Python dictionary (where keys become index labels), from a NumPy `ndarray`, or from a scalar value broadcast across a supplied `index` list. When reading a CSV file with `pd.read_csv()`, indexing a single column name returns a `pandas.core.series.Series` object that supports Python-style slicing.

```python
import numpy as np
import pandas as pd

s_dict = pd.Series({0: "Ajay", 1: "Jay", 2: "Vijay"})      # dtype: object
s_arr = pd.Series(np.array([51, 65, 48, 59, 68]))        # dtype: int64
s_scalar = pd.Series(10, index=[0, 1, 2, 3, 4, 5])       # repeats 10 six times

df = pd.read_csv("WHO_first9cols.csv")
country_series = df["Country"]                           # Series of 202 names
print(df.shape)                                          # (202, 9)
print(df.columns)
print(df.dtypes)
print(country_series[-5:])
```

Inspecting `df.shape` confirms 202 rows and 9 columns, `df.columns` returns an `Index` of the 9 column names (`Country`, `CountryID`, `Continent`, and six development indicators), and `df.dtypes` reveals `object` for `Country`, `int64` for `CountryID` and `Continent`, and `float64` for the remaining six columns. Slicing `country_series[-5:]` returns the final five entries (indices 197 through 201: `Vietnam`, `West Bank and Gaza`, `Yemen`, `Zambia`, and `Zimbabwe`).

## Describing pandas DataFrames

Once data is loaded, pandas provides built-in summary methods that skip missing (`NaN`) entries automatically and characterize center, spread, and distribution shape.

- `describe()`: generates a summary table containing `count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, and `max` for numeric columns (sometimes misspelled `describes` in older notes).
- `count()`: returns the number of non-`NaN` observations in each column or Series.
- `median()`: returns the 50th percentile of values along each numeric column.
- `min()` and `max()`: return the smallest and largest non-null values in each column.
- `mode()`: returns the most frequently occurring value or values in each column.
- `var()` and `std()`: compute the sample variance and its square root, the standard deviation.
- `mad()`: previously computed mean absolute deviation around the mean, but was removed in pandas 2.0; compute `(s - s.mean()).abs().mean()` instead.
- `skew()` and `kurt()`: measure distribution asymmetry (skewness) and tail heaviness or peakedness (kurtosis).

### Worked example: summarizing WHO indicators

Running summary methods on `WHO_first9cols.csv` highlights both data scale and missingness before cleaning. Calling `df.count()` reports `202` for `Country` and `CountryID`, `189` for `Population (in thousands) total`, and only `131` for `Adult literacy rate (%)`, showing that 71 literacy entries are missing. Calling `df.describe()` summarizes the eight numeric columns: for `CountryID`, `count` is `202` and `mean` is `101.5`; for `Adult literacy rate (%)`, `count` is `131`, `mean` is `78.871756`, `std` is `20.415760`, and the `50%` quartile (`median`) is `86.5`. Because `mean` (`78.87`) lies below `median` (`86.5`), adult literacy is left-skewed.

```python
print(df.count())
print(df.describe())
print(df.median(numeric_only=True))
print(df.std(numeric_only=True))
```

:::caution[Common mistake]
Calling `df.median()` or `df.std()` without `numeric_only=True` on a mixed-type DataFrame raises a `TypeError` in pandas 2.0 and later because string columns like `Country` cannot be averaged, and calling `df.mad()` raises an `AttributeError` because `mad()` was removed in pandas 2.0.
:::
