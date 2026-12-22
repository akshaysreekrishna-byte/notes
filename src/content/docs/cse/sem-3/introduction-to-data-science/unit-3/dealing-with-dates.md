---
title: "Dealing with Dates in pandas"
description: "How pandas parses, indexes, slices, resamples, shifts, and performs arithmetic on dates and time intervals."
---

Raw datasets—such as server logs, sensor readings, or economic tables fetched using methods in [Reading and Querying Quandl Data](../reading-quandl-data/)—usually store dates as plain strings like `"15-03-2025"`. String sorting puts `"15-01-2025"` after `"02-12-2025"`, and string columns cannot compute elapsed days or group records by calendar month. pandas solves this by converting text into specialized date objects integrated with [pandas Series and DataFrames](../pandas-series-and-dataframes/).

:::note[Definition]
A **`Timestamp`** is pandas's scalar representation of a single instant in time, a **`DatetimeIndex`** is an ordered index of timestamps enabling calendar-aware selection, and a **`Timedelta`** is a duration representing the difference between two instants.
:::

## Parsing strings with pd.to_datetime

The function `pd.to_datetime()` converts a string, list, or `Series` into `Timestamp` objects or a `datetime64` column. It recognizes ISO-8601 strings such as `"2025-03-15"` automatically, though real-world files often mix day-first and month-first orders. Passing an explicit `format` string—such as `format="%d-%m-%Y"`—eliminates ambiguity and speeds up parsing because pandas does not have to guess the pattern per row. Setting `errors="coerce"` converts unparseable strings into `NaT` (Not a Time), which behaves like `NaN` in [Working with Missing Values](../working-with-missing-values/).

```python
import pandas as pd

raw = pd.Series(["15-01-2025", "02-02-2025", "bad-date"])
parsed = pd.to_datetime(raw, format="%d-%m-%Y", errors="coerce")
print(parsed)
# 0   2025-01-15
# 1   2025-02-02
# 2          NaT
# dtype: datetime64[ns]
```

## Generating sequences and using the .dt accessor

When building synthetic schedules or filling calendar gaps, `pd.date_range()` generates a regular `DatetimeIndex` from a `start` date plus either an `end` date or a `periods` count, spaced by a `freq` string. Common frequency aliases include `"D"` for calendar days, `"B"` for business days, `"W"` for weekly steps ending Sunday, and `"MS"` for month starts. Once a `Series` holds datetime values, its `.dt` accessor exposes vectorised calendar attributes without writing Python loops.

- **`.dt.year`, `.dt.month`, and `.dt.day`:** each property extracts the integer calendar component from every element in the `Series`.
- **`.dt.dayofweek` and `.dt.day_name()`:** the first returns integers from `0` (Monday) to `6` (Sunday), while the second returns full weekday strings.

```python
dates = pd.Series(pd.date_range("2025-01-01", periods=3, freq="MS"))
print(dates.dt.day_name().tolist())
# ['Wednesday', 'Saturday', 'Saturday']
```

## Slicing, filtering, and Timedelta arithmetic

Assigning a `DatetimeIndex` as a DataFrame's index turns calendar strings into slice labels. You can select an entire month with partial-string indexing such as `df.loc["2025-01"]`, or slice a closed interval with `df.loc["2025-01-01":"2025-01-03"]` once the index is sorted. When dates remain in a regular column rather than the index, boolean comparisons such as `df[df["date"] >= "2025-01-03"]` filter rows directly.

Subtracting two `Timestamp` values or datetime columns produces a `Timedelta`, which measures elapsed time in days, hours, and smaller units. Conversely, adding `pd.Timedelta(days=7)` shifts a column of dates forward by one week to compute due dates or lookback windows.

```python
events = pd.DataFrame({
    "start": pd.to_datetime(["2025-01-01", "2025-01-05"]),
    "end": pd.to_datetime(["2025-01-04", "2025-01-12"]),
})
events["duration"] = events["end"] - events["start"]
events["followup"] = events["end"] + pd.Timedelta(days=7)
print(events[["duration", "followup"]])
#   duration   followup
# 0   3 days 2025-01-11
# 1   7 days 2025-01-19
```

## Resampling and shifting time series

Time-series analysis frequently requires changing observation frequency or comparing consecutive periods. The `resample(rule)` method acts like a calendar-aware `groupby`: downsampling aggregates fine-grained rows into coarser buckets such as `resample("W").sum()`, whereas upsampling increases frequency and requires filling newly created gaps. The `shift(k)` method moves data values down by `k` rows (or up when `k` is negative) while keeping the `DatetimeIndex` fixed, allowing direct row-by-row comparisons against prior periods.

### Worked example: daily changes and weekly totals

Consider six consecutive days of shop sales from Wednesday `2025-01-01` through Monday `2025-01-06`. We want the day-over-day change using `shift(1)` and weekly revenue totals using `resample("W")`.

```python
idx = pd.date_range("2025-01-01", periods=6, freq="D")
sales = pd.Series([100, 120, 90, 150, 140, 200], index=idx, name="revenue")

daily_change = sales - sales.shift(1)
weekly_total = sales.resample("W").sum()
```

Because `shift(1)` pushes every reading down one day, `2025-01-01` has no prior value and produces `NaN`, while `2025-01-02` computes $120 - 100 = 20$ and `2025-01-03` computes $90 - 120 = -30$. Because pandas's default `"W"` rule ends each week on Sunday, the first five days (`2025-01-01` through `2025-01-05`) sum to $100 + 120 + 90 + 150 + 140 = 600$ under `2025-01-05`, and Monday `2025-01-06` begins the next weekly bucket ending `2025-01-12` with `200`.

:::caution[Common mistake]
Date-range slicing with `df.loc["2025-01-01":"2025-01-03"]` is **inclusive** of the end date, unlike Python list slicing, and raises a `KeyError` if the `DatetimeIndex` is unsorted—call `df.sort_index()` first. Also distinguish `series.shift(1)`, which moves values to the next timestamp and inserts `NaN` at the start, from `series.shift(1, freq="D")`, which shifts the index timestamps forward while keeping every value intact.
:::
