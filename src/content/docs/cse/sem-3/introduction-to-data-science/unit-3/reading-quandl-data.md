---
title: "Reading and Querying Quandl Data"
description: "How to fetch financial and economic time-series datasets from Quandl into pandas DataFrames and filter them."
---

Quandl provides programmatic access to financial, economic, and alternative datasets directly in Python. Rather than downloading CSV files manually, analysts call `quandl.get()` with a database-and-dataset code to retrieve clean, reproducible series as a `DataFrame` indexed by date (see [pandas Series and DataFrames](../pandas-series-and-dataframes/) for DataFrame structure). Quandl was later acquired by Nasdaq and rebranded as **Nasdaq Data Link** (`nasdaqdatalink`), though the `quandl` library syntax remains common in course materials and existing scripts.

## Fetching and querying datasets

Before making repeated requests, set `quandl.ApiConfig.api_key` to your personal token so anonymous rate limits do not block downloads. Passing query parameters to `quandl.get()` filters data on the server before transfer, leaving local frequency conversion to [Dealing with Dates in pandas](../dealing-with-dates/).

- **Date bounds (`start_date`, `end_date`):** Restrict returned observations to an inclusive ISO date range such as `"2022-01-01"` through `"2023-12-31"`.
- **Server-side aggregation (`collapse`):** Downsample observations before download using `"daily"`, `"weekly"`, `"monthly"`, `"quarterly"`, or `"annual"`.
- **Row limit (`rows`):** Return only the most recent $n$ rows, which keeps exploratory previews fast.

Once the `DataFrame` is in memory, filter records using boolean indexing or `.query()` expressions:

```python
import pandas as pd
import quandl

quandl.ApiConfig.api_key = "YOUR_API_KEY"
df = quandl.get(
    "FRED/GDP",
    start_date="2022-01-01",
    end_date="2023-12-31",
    collapse="annual",
    rows=2,
)
print(df)
# Illustrative DataFrame output:
#                Value
# Date
# 2022-12-31  26000.00
# 2023-12-31  27700.00

filtered_bool = df[df["Value"] > 27000]
filtered_query = df.query("Value > 27000")
print(filtered_query)
#                Value
# Date
# 2023-12-31  27700.00
```
