---
title: "Reading and Querying Quandl Data"
description: "Fetching financial and economic time-series datasets with Quandl or Nasdaq Data Link and filtering them in pandas."
---

Quandl (now rebranded as **Nasdaq Data Link**) is a platform and Python client for retrieving financial, economic, and macroeconomic time-series datasets directly into a [pandas DataFrame](../pandas-series-and-dataframes/) indexed by timestamp. Rather than manually downloading and cleaning CSV files from separate exchanges or government agencies, analysts request a dataset by its code—such as `"FRED/GDP"` or `"WIKI/AAPL"`—and receive structured columns ready for analysis or [dealing with dates](../dealing-with-dates/).

## Fetching and querying datasets

Calling `quandl.get()` (or `nasdaqdatalink.get()` in modern packages) downloads the requested series over HTTPS and supports server-side filtering parameters before the data reaches memory. The `start_date` and `end_date` arguments accept `'YYYY-MM-DD'` strings to bound the time window, while `collapse` resamples the series to `'daily'`, `'weekly'`, `'monthly'`, `'quarterly'`, or `'annual'` intervals. Once returned as a DataFrame, rows can be filtered locally using **boolean indexing** (`df[df['Close'] > 150]`) or the `.query()` method, which evaluates a readable string expression against column names.

```python
import pandas as pd
import nasdaqdatalink  # legacy package name: import quandl

nasdaqdatalink.ApiConfig.api_key = "YOUR_API_KEY"
df = nasdaqdatalink.get(
    "WIKI/AAPL",
    start_date="2017-01-01",
    end_date="2017-12-31",
    collapse="monthly",
)

# Filter with .query() or boolean indexing
active_months = df.query("Close > 150 and Volume > 30000000")
above_150 = df[df["Close"] > 150]
```

:::caution[Common mistake]
Calling `quandl.get()` without setting `ApiConfig.api_key` works only for a small daily quota of anonymous requests before the server blocks further calls with a rate-limit error.
:::
