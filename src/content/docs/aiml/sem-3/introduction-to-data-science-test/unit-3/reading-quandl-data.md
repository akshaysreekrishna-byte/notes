---
title: "Reading and Querying Quandl Data"
description: "Fetching financial and economic time-series with Quandl or Nasdaq Data Link and querying the resulting DataFrame."
---

**Quandl** is a financial and economic data platform that returns historical time-series directly as a [pandas DataFrame](../pandas-series-and-dataframes/) indexed by date. Analysts use it to pull stock prices, macroeconomic indicators, and commodity rates straight into Python without manually downloading CSV files. Because Quandl was rebranded to **Nasdaq Data Link**, older code imports `quandl` while modern Python projects install `nasdaqdatalink` with the same `get()` interface.

## Fetching time-series with `get()`

Both `quandl.get()` and `nasdaqdatalink.get()` take a dataset code string (`"DATABASE/DATASET"`) and optional parameters that filter and resample rows on the server before download.

- **Authentication:** Set `nasdaqdatalink.ApiConfig.api_key` (or `quandl.ApiConfig.api_key`) to your account token before calling `get()` so requests avoid anonymous rate limits.
- **Date bounds:** Pass `start_date` and `end_date` as `"YYYY-MM-DD"` strings to fetch only the required window instead of decades of history (see [dealing with dates](../dealing-with-dates/) for local timestamp parsing).
- **Frequency (`collapse`):** Downsample observations on the server to `"daily"`, `"weekly"`, `"monthly"`, or `"annual"` intervals instead of returning uncollapsed raw rows.

## Querying the returned DataFrame

Once `get()` returns a `DataFrame`, you filter rows locally using either `.query()` expressions or boolean indexing.

```python title="quandl_query.py"
import nasdaqdatalink  # legacy equivalent: import quandl

nasdaqdatalink.ApiConfig.api_key = "YOUR_API_KEY"

df = nasdaqdatalink.get(
    "LBMA/SILVER",
    start_date="2023-01-01",
    end_date="2023-12-31",
    collapse="monthly",
)

high_months = df.query("USD > 24.0")
filtered = df[(df["USD"] > 24.0) & (df["EUR"] > 22.0)]
```

The `.query()` method evaluates a string condition directly against column names, whereas boolean indexing combines bracketed masks using `&` or `|` inside parentheses.

:::caution[Common mistake]
In `.query()`, column names containing spaces or punctuation (such as `Adj. Close`) must be wrapped in backticks like `` `Adj. Close` > 150 ``, otherwise pandas raises a syntax error.
:::
