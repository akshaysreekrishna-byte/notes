---
title: "Grouping and Joining DataFrames"
description: "How to summarize groups with groupby and combine tables using merge, join, and concat in pandas."
---

Real datasets rarely arrive in a single ready-to-analyze table. Transaction logs store individual records that must be summarized per category, while attributes such as department names or customer tiers live in separate lookup tables. In `pandas`, grouping collapses or enriches subsets of rows using shared category labels, and joining combines multiple [pandas Series and DataFrames](../pandas-series-and-dataframes/) along common keys or axes.

:::note[Definition]
The **split-apply-combine** pattern divides a DataFrame into groups based on one or more keys, applies a function independently to each group, and combines the results into a new Series or DataFrame.
:::

## Grouping with groupby

Calling `df.groupby(key)` does not compute any numbers immediately; it returns a lazy `DataFrameGroupBy` object that records which row indices belong to each distinct key value. Passing a single column name such as `df.groupby("dept")` creates one group per unique value in `"dept"`. Passing a list of columns such as `df.groupby(["dept", "region"])` groups by every observed pair of values and produces a hierarchical `MultiIndex` in the combined output.

When you need a two-dimensional cross-tabulation with one grouping variable on the rows and another across the columns, see [Creating Pivot Tables in pandas](../pandas-pivot-tables/).

### Applying agg, transform, and filter

Once the groups are defined, three methods cover almost all group-level operations, each returning a different output shape.

- **Aggregation (`agg`):** reduces each group to a single summary row using one function or a dictionary mapping columns to functions such as `{"amount": ["sum", "mean"]}`.
- **Transformation (`transform`):** computes a group statistic and broadcasts that value back to every row in the original group, preserving the input DataFrame's index and row count.
- **Filtration (`filter`):** evaluates a boolean predicate on each entire group and returns only the rows belonging to groups where the predicate is `True`.

```python
import pandas as pd

sales = pd.DataFrame({
    "dept": ["CS", "CS", "EE", "EE"],
    "region": ["N", "S", "N", "N"],
    "amount": [100, 140, 80, 120],
})

summary = sales.groupby("dept")["amount"].agg(["sum", "mean"])
# CS -> sum: 240, mean: 120.0 | EE -> sum: 200, mean: 100.0

by_pair = sales.groupby(["dept", "region"])["amount"].sum()
# (CS, N): 100 | (CS, S): 140 | (EE, N): 200

centered = sales["amount"] - sales.groupby("dept")["amount"].transform("mean")
# Series: [-20.0, 20.0, -20.0, 20.0]

high_dept = sales.groupby("dept").filter(lambda g: g["amount"].sum() > 210)
# Keeps rows 0 and 1 (both CS rows, since 240 > 210)
```

Notice why `transform` is essential for row-level normalization: `summary` has only two rows (`CS` and `EE`), whereas `transform("mean")` returns four values aligned to `sales.index`, allowing direct subtraction from `sales["amount"]`.

## Joining tables with merge, join, and concat

Choosing the right combining function depends on whether tables share column keys, share row indices, or simply need stacking along an axis.

| Function | Matches on | Default behavior | Primary use case |
|---|---|---|---|
| `pd.merge` | Column values (or indices) | Inner join on common columns | Relational database-style joins on keys |
| `DataFrame.join` | Row index labels | Left join on index | Attaching columns to an indexed table |
| `pd.concat` | Axis alignment | Outer stack along `axis=0` | Appending rows or gluing column blocks |

### Merge join types and key arguments

The `pd.merge` function pairs rows from a left DataFrame and a right DataFrame wherever their key values match. The `how` parameter controls which unmatched rows survive into the result.

- **Inner join (`how="inner"`):** keeps only rows whose key appears in both DataFrames, dropping all unmatched rows.
- **Left join (`how="left"`):** retains every row from the left DataFrame and fills missing right-side fields with `NaN`.
- **Right join (`how="right"`):** retains every row from the right DataFrame and fills missing left-side fields with `NaN`.
- **Outer join (`how="outer"`):** retains all keys from both DataFrames and inserts `NaN` wherever a match does not exist on either side.

When both tables share the same key column name, pass `on="emp_id"`. When the key columns have different names, pass `left_on` and `right_on`; pandas retains both key columns in the merged output so neither identifier is lost. Methods for cleaning the `NaN` entries introduced by left, right, and outer joins are covered in [Working with Missing Values](../working-with-missing-values/).

```python
emp = pd.DataFrame({"emp_id": [1, 2, 3], "dept_id": ["D1", "D2", "D3"]})
dept = pd.DataFrame({"id": ["D1", "D2", "D4"], "name": ["AI", "DB", "ML"]})

inner = pd.merge(emp, dept, left_on="dept_id", right_on="id", how="inner")
# Rows for D1 and D2 only (emp_id 1 and 2)

outer = pd.merge(emp, dept, left_on="dept_id", right_on="id", how="outer")
# Keeps D1, D2, D3 (name=NaN), and D4 (emp_id=NaN)
```

### Index joins and axis concatenation

When two DataFrames already use meaningful labels in their row indices, `left.join(right)` provides a concise shorthand that matches indices and defaults to `how="left"`. By contrast, `pd.concat` takes a list of DataFrames and glues them along an axis without relational key matching: `axis=0` stacks rows vertically and aligns column names, whereas `axis=1` places tables side by side and aligns row indices using outer alignment by default. Passing `ignore_index=True` during vertical concatenation creates a clean `0, 1, 2, ...` RangeIndex instead of keeping duplicate original indices.

```python
left = pd.DataFrame({"score": [85, 92]}, index=["A", "B"])
right = pd.DataFrame({"grade": ["B", "A"]}, index=["A", "C"])
extra = pd.DataFrame({"score": [78]}, index=["C"])

joined = left.join(right)
# Index A: score=85, grade="B" | Index B: score=92, grade=NaN

stacked = pd.concat([left, extra], axis=0)
# Index A: 85, B: 92, C: 78

side_by_side = pd.concat([left, right], axis=1)
# Index A: (85, "B"), B: (92, NaN), C: (NaN, "A")
```

:::caution[Common mistake]
Two subtle errors cost marks in exams and cause silent bugs in pipelines. First, if a merge key appears $m$ times in the left table and $n$ times in the right table, `pd.merge` produces a Cartesian product of $m \times n$ rows for that key instead of raising an error. Second, vertically stacking tables with `pd.concat([a, b], axis=0)` without `ignore_index=True` leaves duplicate integer index labels (`0, 1, 0, 1`), which causes `.loc[0]` to return multiple rows.
:::
