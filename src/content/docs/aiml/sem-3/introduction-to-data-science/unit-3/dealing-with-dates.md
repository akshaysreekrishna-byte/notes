---
title: "Dealing with Dates in pandas"
description: "Why calendar dates need specialized types and how pandas parses, generates, validates, and resamples time-series data."
---

Plain text strings like `"10-01-2024"` and `"2-01-2024"` cannot represent dates reliably because alphabetical sorting places `"10"` before `"2"`, and string values cannot answer how many days separate two events. Time-series analysis requires numerical timestamps with built-in calendar rules for month lengths, leap years, and time zones. In [pandas Series and DataFrames](../pandas-series-and-dataframes/), date handling converts raw strings and numbers into `datetime64[ns]` values stored in a `Timestamp` or a `DatetimeIndex`, building on the typed arrays introduced in [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/).

:::note[Definition]
A **`Timestamp`** is the pandas representation of a single point in time, a **`DatetimeIndex`** is an ordered array of timestamps used as a row index or generated sequence, and **`NaT`** (Not a Time) is the sentinel value marking a missing or unparseable date.
:::

## Why dates are tricky in computing

Calendar data breaks naive integer and text encodings for three historical and structural reasons that directly shaped modern libraries.

- **The Y2K bug:** Legacy software stored years as two decimal digits to save memory, so the year 2000 appeared as `00` and sorted before `99` (1999), corrupting age, interest, and expiration calculations.
- **The Year 2038 problem:** Systems that count seconds since `1970-01-01 00:00:00 UTC` using a signed 32-bit integer overflow at $2^{31} - 1 = 2{,}147{,}483{,}647$ seconds (`2038-01-19 03:14:07 UTC`), wrapping around to negative timestamps in 1901; pandas avoids this limit by using 64-bit integer nanosecond storage (`datetime64[ns]`).
- **Time zones and regional formats:** Daylight saving transitions skip or repeat local clock hours, while numeric strings like `04/05/2020` mean April 5 in `MM/DD/YYYY` notation and May 4 in `DD/MM/YYYY` notation unless an explicit format or ISO 8601 (`YYYY-MM-DD`) is enforced.

## Generating date sequences with `pd.date_range`

Creating synthetic schedules or aligning sensor readings over regular intervals uses `pd.date_range()`, which accepts a start date, a `periods` count, and a `freq` offset code to build a `DatetimeIndex` without manual calendar loops. Passing `freq='D'` steps by one calendar day, while `'B'` steps by business days and `'W'` steps weekly.

```python
import pandas as pd

dates = pd.date_range('01-01-2000', periods=45, freq='D')
print(dates)
# DatetimeIndex(['2000-01-01', '2000-01-02', ..., '2000-02-14'],
#               dtype='datetime64[ns]', length=45, freq='D')
```

The 45-day sequence runs from `2000-01-01` through `2000-02-14` because January has 31 days ($31 + 14 = 45$). Note that the lecture slides refer to "January 1, 2020" in prose while passing `'01-01-2000'` in code; the code determines the actual output year (`2000`).

| Object | Scope | Underlying role | Missing counterpart |
|---|---|---|---|
| `Timestamp` | Single scalar instant | Pandas equivalent of Python `datetime` | `NaT` |
| `DatetimeIndex` | Sequence of instants | Index supporting slicing and resampling | `NaT` inside index |
| `datetime64[ns]` Series | Column of instants | Vectorized column enabling `.dt` accessors | `NaT` inside Series |

## Parsing strings with `pd.to_datetime` and `NaT`

External CSV files and financial feeds—such as those covered in [Reading and Querying Quandl Data](../reading-quandl-data/)—deliver dates as plain text strings that must be parsed before time-based filtering works. Calling `pd.to_datetime()` on a single string returns a `Timestamp`, whereas passing a list or Series returns a `DatetimeIndex` or a `datetime64[ns]` Series. Supplying a `format` string such as `'%Y%m%d'` tells pandas the exact four-digit year, two-digit month, and two-digit day layout, preventing day-month swaps and speeding up parsing.

Real datasets often contain corrupted entries alongside valid timestamps, so `pd.to_datetime()` provides the `errors` parameter to control failure behavior step by step. Under the default setting (`errors='raise'`), a single unparseable string raises a `ValueError` and stops conversion; changing to `errors='coerce'` turns invalid strings into `NaT`, which behaves like `NaN` in [Working with Missing Values](../working-with-missing-values/).

```python
import pandas as pd

epoch = pd.to_datetime('1/1/1970')          # Timestamp('1970-01-01 00:00:00')
parsed = pd.to_datetime(['20200101', '20200102'], format='%Y%m%d')
# DatetimeIndex(['2020-01-01', '2020-01-02'], dtype='datetime64[ns]', freq=None)

cleaned = pd.to_datetime(['20200101', 'not a date'], errors='coerce')
# DatetimeIndex(['2020-01-01', 'NaT'], dtype='datetime64[ns]', freq=None)
```

## Extracting components and resampling time series

Once a column holds `datetime64[ns]` values, the `.dt` accessor exposes vectorized calendar fields—including `.dt.year`, `.dt.month`, `.dt.day`, and `.dt.day_name()`—on every element at once without Python loops. When timestamps serve as a DataFrame's `DatetimeIndex`, the `.resample()` method acts as a time-aware version of [Grouping and Joining DataFrames](../grouping-and-joining-dataframes/), bucketing observations into fixed calendar windows such as weekly (`'W'`) or daily (`'D'`) bins before applying an aggregation like `.sum()` or `.mean()`.

### Worked example: cleaning and weekly resampling

Suppose a store records daily sales from Friday, January 5 to Tuesday, January 9, 2024, with one corrupted date string in the raw log.

```python
import pandas as pd

df = pd.DataFrame({
    'date_str': ['2024-01-05', '2024-01-06', 'bad-date', '2024-01-08', '2024-01-09'],
    'sales': [120, 150, 999, 200, 180]
})

df['date'] = pd.to_datetime(df['date_str'], format='%Y-%m-%d', errors='coerce')
df['weekday'] = df['date'].dt.day_name()
valid = df.dropna(subset=['date']).set_index('date')
weekly_sales = valid['sales'].resample('W').sum()
```

**Step 1.** Parsing with `errors='coerce'` turns `'bad-date'` into `NaT` instead of crashing, while `.dt.day_name()` labels the valid rows `'Friday'`, `'Saturday'`, `'Monday'`, and `'Tuesday'`.

**Step 2.** Dropping the `NaT` row removes the invalid `999` sales record and sets `date` as a `DatetimeIndex`.

**Step 3.** Resampling with `'W'` (weeks ending on Sunday) groups `2024-01-05` and `2024-01-06` into the week ending `2024-01-07` ($120 + 150 = 270$), and groups `2024-01-08` and `2024-01-09` into the week ending `2024-01-14` ($200 + 180 = 380$).

:::caution[Common mistake]
Calling `pd.to_datetime()` without `errors='coerce'` on uncleaned data raises `ValueError` at the first malformed entry, and passing ambiguous strings like `'01-04-2024'` without an explicit `format` string risks swapping day and month silently.
:::
