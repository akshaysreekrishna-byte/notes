---
title: "Slicing, Boolean, and Fancy Indexing"
description: "Extracting subarrays and filtering elements in NumPy using start:stop:step slicing, boolean masks, and integer index arrays."
---

Data analysis rarely operates on an entire dataset at once; instead, programs routinely extract time windows, filter out invalid sensor readings, or select specific rows from a matrix. Basic indexing selects a single value from a [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/) `ndarray`, whereas slicing, boolean indexing, and fancy indexing extract multiple elements at once in compiled C loops rather than slow Python `for` loops.

:::note[Definition]
**Slicing** extracts a contiguous or evenly spaced subarray using `start:stop:step` bounds. **Boolean indexing** filters elements using a truth-value mask, and **fancy indexing** selects elements at explicit positions listed in an integer array or list.
:::

## Slicing NumPy arrays

A NumPy slice follows the syntax `arr[start:stop:step]`, which extracts elements beginning at `start` (inclusive), advancing by `step`, and stopping before `stop` (exclusive). When any parameter is omitted, NumPy defaults `start` to `0`, `stop` to the axis length, and `step` to `1`. Indices work from both ends of an axis: positive indices count forward from `0`, while negative indices count backward from `-1` at the last element.

```text
Value:           [  0,   1,   2,   3,   4,   5,   6,   7,   8,   9 ]
Positive index:     0    1    2    3    4    5    6    7    8    9
Negative index:   -10   -9   -8   -7   -6   -5   -4   -3   -2   -1
```

Because `stop` is exclusive, `arr[3:6]` collects indices `3`, `4`, and `5` while omitting index `6`. Omitting `stop` in `arr[3:]` runs from index `3` through the end of the array, and `arr[-3:]` starts three elements from the right (at index `-3`, value `7`) and runs to the end. Adding a stride in `arr[2:7:2]` starts at index `2`, jumps by `2`, and stops before `7`, yielding indices `2`, `4`, and `6`. Crucially, basic slicing returns a **view** of the original array rather than duplicating memory: assigning to a slice modifies the underlying array in place. For the full memory mechanics of views versus copies, see [NumPy Views and Copies](../numpy-views-and-copies/).

```python
import numpy as np

arr = np.arange(0, 10)  # [0 1 2 3 4 5 6 7 8 9]
print(arr[3:6])         # [3 4 5]
print(arr[3:])          # [3 4 5 6 7 8 9]
print(arr[-3:])         # [7 8 9]
print(arr[2:7:2])       # [2 4 6]

sub = arr[3:6]
sub[0] = 99             # mutates arr[3] because sub is a view
print(arr)              # [ 0  1  2 99  4  5  6  7  8  9]
```

## Boolean indexing

Boolean indexing selects elements based on value rather than position, which solves the common task of filtering records that meet a threshold. Evaluating a relational expression such as `arr > 30` compares every element against `30` and produces a boolean array of the exact same shape containing `True` and `False`. Passing that boolean array inside `arr[...]` instructs NumPy to gather every entry aligned with `True` and return the matching values as a new 1D array.

Compound conditions combine comparisons elementwise with `&` (logical AND) and `|` (logical OR), with each condition wrapped in parentheses so operator precedence does not bind the bitwise operator before the comparison. When comparing arrays of different shapes, NumPy relies on shape compatibility rules covered in [Broadcasting Arrays](../numpy-broadcasting/). Unlike slicing, boolean indexing always allocates and returns a new copy in memory because the surviving elements are rarely contiguous.

```python
import numpy as np

arr = np.arange(21, 41, 2)  # [21 23 25 27 29 31 33 35 37 39]
mask = arr > 30             # [False False False False False True True True True True]
print(arr[mask])            # [31 33 35 37 39]
print(arr[(arr > 25) & (arr < 35)])  # [27 29 31 33]
```

## Fancy indexing

Fancy indexing passes a Python list or NumPy array of integer indices inside `[]` to pick elements in arbitrary order, including non-adjacent positions or repeated indices. On a 1D array, `arr[[4, 1, 4]]` returns a three-element array built from positions `4`, `1`, and `4` again. On a 2D matrix shaped with [Manipulating Array Shapes, Stacking, and Partitioning](../manipulating-array-shapes/) `reshape()`, passing a single list of integers selects whole rows along axis `0`, whereas passing two index lists `arr[rows, cols]` pairs corresponding coordinates to extract individual `(row, col)` entries. Like boolean indexing, fancy indexing always returns a copy rather than a view.

```python
import numpy as np

vec = np.array([10, 20, 30, 40, 50])
print(vec[[4, 1, 4]])  # [50 20 50]

mat = np.arange(1, 21).reshape(5, 4)
print(mat[[1, 2]])
# [[ 5  6  7  8]
#  [ 9 10 11 12]]

print(mat[[2, 3]])
# [[ 9 10 11 12]
#  [13 14 15 16]]

print(mat[[0, 2, 4], [1, 3, 0]])  # [ 2 12 17]
```

## Comparing selection methods and avoiding common errors

Choosing among slicing, boolean indexing, and fancy indexing depends on whether you are selecting by regular position, by value condition, or by an irregular list of coordinates, and whether modifying the result should affect the original array.

| Method | Selector inside `[]` | Result shape | Memory behavior |
|---|---|---|---|
| Slicing | `start:stop:step` bounds | Subarray of same dimensions | Returns a view sharing data |
| Boolean indexing | Boolean mask array | Flattened 1D array of matches | Returns an independent copy |
| Fancy indexing | List or array of integers | Matches index array shape | Returns an independent copy |

### Worked scenario: filtering and inspecting exam scores

Suppose four students take three lab quizzes, stored in a `4 x 3` NumPy array `scores`. You first extract the last two quizzes for students at row indices `1` and `2` by combining fancy row indexing with column slicing, and then collect all individual quiz scores of `80` or above using a boolean mask.

```python
import numpy as np

scores = np.array([
    [72, 88, 65],
    [91, 54, 79],
    [60, 84, 95],
    [48, 70, 82],
])

selected = scores[[1, 2], 1:]   # rows 1 and 2, columns 1 onward
print(selected)
# [[54 79]
#  [84 95]]

high_scores = scores[scores >= 80]
print(high_scores)               # [88 91 84 95 82]
```

:::caution[Common mistake]
Students frequently lose marks on three traps: treating `stop` as inclusive (`arr[3:6]` stops at index `5`, not `6`), confusing `mat[[1, 2]]` (rows `1` and `2`) with `mat[1, 2]` (the single scalar at row `1`, column `2`), and using Python's `and` or `or` instead of `&` or `|` inside boolean masks, which raises a `ValueError` because NumPy arrays cannot evaluate as a single truth value.
:::
