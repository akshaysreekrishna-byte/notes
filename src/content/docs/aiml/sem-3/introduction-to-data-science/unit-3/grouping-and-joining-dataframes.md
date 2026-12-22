---
title: "Grouping and Joining DataFrames"
description: "How pandas groups rows using split-apply-combine and combines DataFrames with merge, join, and concat."
---

Raw datasets stored in [pandas Series and DataFrames](../pandas-series-and-dataframes/) rarely arrive in the final layout needed for analysis. Analysts frequently need to summarize metrics by category, such as mean marks per department, or combine records stored across separate tables, such as student profiles and exam scores. Pandas addresses both tasks through grouping operations modeled on the relational `GROUP BY` clause and joining operations modeled on SQL table joins.

:::note[Definition]
**Split-apply-combine** is a three-step aggregation strategy: split a dataset into subsets sharing a key, apply a function independently to each subset, and combine the per-group results into one output structure.
:::

## Grouping with split-apply-combine

Calling `df.groupby('col')` does not perform any arithmetic immediately. Instead, pandas builds a `GroupBy` object that maps each distinct value of the grouping key to its matching row indices. Applying an aggregation method then evaluates that function on each group separately and combines the results into a new Series or DataFrame indexed by the group keys.

```text
Input rows         Split by Dept          Apply mean()        Combine
Dept | Marks       CS:  [80, 90]   --->   CS:  85.0    --->   Dept | Marks
CS   | 80          ECE: [70, 76]   --->   ECE: 73.0           CS   | 85.0
ECE  | 70                                                     ECE  | 73.0
CS   | 90
ECE  | 76
```

Once grouped, built-in aggregate methods such as `mean()`, `sum()`, `min()`, `max()`, and `count()` compute summary statistics across numeric columns. Passing a list of columns such as `df.groupby(['Dept', 'Year'])` creates one group per observed `(Dept, Year)` pair and returns a hierarchically indexed (`MultiIndex`) output; when you want a two-dimensional cross-tabulated grid instead of stacked row labels, see [Creating Pivot Tables in pandas](../pandas-pivot-tables/).

Beyond single summary methods, `GroupBy` provides three general-purpose operations that differ in what they return:

- **`agg()` (aggregation):** reduces each group to a single summary value per metric and accepts a list of functions or a column-to-function dictionary.
- **`transform()` (transformation):** computes a group-level statistic and broadcasts it back to the original row index, returning an object of the exact same length as the input DataFrame.
- **`filter()` (filtration):** tests a group-level Boolean predicate on each subset and returns only the original rows from groups where the condition evaluates to `True`.

### Worked example: summarizing department scores

Suppose a DataFrame holds four student records with `Dept`, `Year`, and `Marks`. Grouping by `Dept` yields five standard aggregates at once, `transform()` attaches each student's department average alongside their own score, and `filter()` keeps only departments whose average exceeds 75.

```python
import pandas as pd

df = pd.DataFrame({
    'Dept': ['CS', 'ECE', 'CS', 'ECE'],
    'Year': [2, 2, 3, 2],
    'Marks': [80, 70, 90, 76],
})

summary = df.groupby('Dept')['Marks'].agg(['count', 'min', 'max', 'mean', 'sum'])
#       count  min  max  mean  sum
# Dept
# CS        2   80   90  85.0  170
# ECE       2   70   76  73.0  146

df['Dept_Mean'] = df.groupby('Dept')['Marks'].transform('mean')
# CS rows receive 85.0; ECE rows receive 73.0

high_scoring = df.groupby('Dept').filter(lambda g: g['Marks'].mean() > 75)
# Keeps only the two CS rows (mean 85.0 > 75)
```

## Joining and concatenating DataFrames

Tabular data is commonly split across related tables, such as a roster keyed by `ID` and a marks table keyed by `ID`. Pandas provides three complementary tools: `pd.merge()` performs database-style joins on shared columns, `DataFrame.join()` aligns two DataFrames by their row indices, and `pd.concat()` stacks DataFrames vertically along rows (`axis=0`) or horizontally along columns (`axis=1`). In `pd.merge(left, right, on='ID', how=...)`, the `how` argument determines which keys appear when rows do not match across both tables.

| Join type (`how`) | Keys retained in output | Unmatched cells filled with |
|---|---|---|
| `inner` (default) | Only keys present in both tables | No unmatched rows kept |
| `left` | All keys from the left table | `NaN` for missing right columns |
| `right` | All keys from the right table | `NaN` for missing left columns |
| `outer` | Union of keys from both tables | `NaN` for missing left or right columns |

Unlike `pd.merge()`, which matches on named key columns (or `left_on` and `right_on` when column names differ), `left_df.join(right_df, how='left')` joins directly on the DataFrame index and defaults to a `left` join. By contrast, `pd.concat([df1, df2], axis=0)` stacks rows vertically by aligning column headers without matching key values across rows. Whenever outer joins or mismatched columns introduce `NaN` entries, handle them using the methods in [Working with Missing Values](../working-with-missing-values/).

### Worked example: merging and concatenating student tables

Consider a `students` table with IDs `1, 2, 3` and a `scores` table with IDs `2, 3, 4`. An `inner` merge retains only the overlapping IDs `2` and `3`, a `left` merge preserves student `1` with `NaN` for `Score`, `join()` matches on `ID` once set as the index, and `pd.concat()` appends a new student row.

```python
students = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['Asha', 'Bala', 'Chitra']})
scores = pd.DataFrame({'ID': [2, 3, 4], 'Score': [88, 92, 79]})

inner_df = pd.merge(students, scores, on='ID', how='inner')
# Rows: (2, Bala, 88), (3, Chitra, 92)

left_df = pd.merge(students, scores, on='ID', how='left')
# Rows: (1, Asha, NaN), (2, Bala, 88.0), (3, Chitra, 92.0)

indexed_join = students.set_index('ID').join(scores.set_index('ID'), how='outer')
# Index 1, 2, 3, 4 with NaN where Name or Score is absent

extra = pd.DataFrame({'ID': [4], 'Name': ['Deepa']})
all_students = pd.concat([students, extra], axis=0, ignore_index=True)
# Four rows (Asha, Bala, Chitra, Deepa) with index 0, 1, 2, 3
```

:::caution[Common mistake]
Two pitfalls frequently cost exam marks. First, `groupby()` excludes rows whose grouping key is `NaN` unless you pass `dropna=False`, so group counts may total less than `len(df)`. Second, `pd.merge()` defaults to `how='inner'` (dropping unmatched keys), whereas `DataFrame.join()` defaults to `how='left'` on the index; using `pd.concat(..., axis=1)` instead of `pd.merge()` aligns rows by index rather than by a shared key column.
:::
