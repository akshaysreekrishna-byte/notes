---
title: "Slicing, Boolean, and Fancy Indexing"
description: "How to extract, filter, and reorder NumPy array elements using basic slicing, boolean masks, and integer array indexing."
---

Extracting subsets of an array without writing Python loops is central to numerical computing. Once data is stored in an `ndarray` (see [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/)), NumPy provides three indexing mechanisms: basic slicing for regular strided ranges, boolean indexing for value-based filtering, and fancy indexing for arbitrary integer positions. Choosing between them affects both the shape of the result and whether modifying the result alters the original array.

## Basic slicing in 1D and multiple dimensions

Basic slicing selects a regularly spaced subset along each axis using `start:stop:step` notation. The `start` index is inclusive, `stop` is exclusive, and `step` controls the stride between selected elements. Omitting `start` defaults to `0`, omitting `stop` defaults to the axis length, and omitting `step` defaults to `1`. Negative indices count backward from the end of an axis (`-1` is the last element), and a negative `step` traverses backward, so `arr[::-1]` reverses a 1D array.

In multi-dimensional arrays, slices for different axes are separated by commas inside a single pair of brackets, as in `matrix[row_slice, col_slice]`. When an array has three or more dimensions and you only want to slice the leading or trailing axes, the ellipsis (`...`) expands automatically to as many full `:` slices as needed to cover the remaining axes. Because every slice has a constant step size, basic slicing returns a **view** into the original memory buffer rather than copying data; mutating a slice modifies the parent array, as detailed in [NumPy Views and Copies](../numpy-views-and-copies/).

```python
import numpy as np

a = np.array([10, 20, 30, 40, 50, 60])
print(a[1:5:2])   # [20 40]
print(a[-3:])     # [40 50 60]
print(a[::-1])    # [60 50 40 30 20 10]

grid = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12]])
sub = grid[:2, 1::2]
print(sub)
# [[2 4]
#  [6 8]]

sub[0, 0] = 99
print(grid[0, 1])  # 99 (modified through the view)

cube = np.arange(24).reshape(2, 3, 4)
print(cube[..., 0])  # equivalent to cube[:, :, 0], shape (2, 3)
```

## Boolean indexing with masks

Boolean indexing filters elements according to their values rather than their positions. Evaluating a comparison such as `scores >= 60` applies the test element-wise using [Broadcasting Arrays](../numpy-broadcasting/) rules and produces a boolean array called a **mask** with the same shape as the input. Passing that mask inside `scores[mask]` returns a flat 1D array containing every element where the mask is `True`, in row-major order.

To combine multiple conditions, NumPy requires the element-wise bitwise operators `&` (and), `|` (or), and `~` (not). Each condition must be wrapped in parentheses because bitwise operators have higher operator precedence than comparison operators (`<`, `>`, `==`). Boolean indexing always returns a **copy** when reading data, so changing the returned 1D array leaves the original untouched, whereas assigning directly through `scores[mask] = 0` updates the matching entries in place.

```python
import numpy as np

scores = np.array([[45, 82, 67],
                   [91, 55, 74]])
mask = (scores >= 60) & (scores < 90)
print(mask)
# [[False  True  True]
#  [False False  True]]

print(scores[mask])  # [82 67 74]

scores[~(scores >= 60)] = 0
print(scores)
# [[ 0 82 67]
#  [91  0 74]]
```

:::caution[Common mistake]
Students frequently write `(scores >= 60) and (scores < 90)` or omit parentheses as in `scores >= 60 & scores < 90`. Python's `and`, `or`, and `not` expect a single truth value and raise `ValueError: The truth value of an array with more than one element is ambiguous`, while missing parentheses cause `60 & scores` to evaluate first and fail or give wrong results.
:::

## Fancy indexing with integer arrays

Fancy indexing passes a list or integer `ndarray` as an index to select elements in an arbitrary order, skip non-uniform gaps, or repeat entries. In 1D, `a[[3, 0, 3]]` gathers the fourth element, the first element, and the fourth element again. Because arbitrary selections do not follow a constant memory stride, fancy indexing always returns a **copy** of the selected data.

In multi-dimensional arrays, passing integer index arrays for multiple axes pairs corresponding elements rather than forming a rectangular subgrid. Given `row_idx = [0, 2]` and `col_idx = [1, 3]`, the expression `grid[row_idx, col_idx]` pairs `(0, 1)` and `(2, 3)` to return a 1D array of two elements. To extract the rectangular submatrix formed by all combinations of those rows and columns instead, use `np.ix_(row_idx, col_idx)` or combine a slice with one integer index array.

```python
import numpy as np

vals = np.array([100, 200, 300, 400])
picked = vals[[3, 0, 3]]
print(picked)  # [400 100 400]

mat = np.array([[11, 12, 13, 14],
                [21, 22, 23, 24],
                [31, 32, 33, 34]])
rows = np.array([0, 2])
cols = np.array([1, 3])
print(mat[rows, cols])         # [12 34] (paired coordinates)
print(mat[np.ix_(rows, cols)])
# [[12 14]
#  [32 34]]
```

## Comparing indexing modes

Choosing the right indexing mode prevents shape mismatches and unexpected side effects during array updates.

| Mode | Index expression | Result shape | Memory behavior |
|---|---|---|---|
| Basic slicing | `start:stop:step` or `...` | Preserves dimensionality (unless integer scalar index drops an axis) | View (shares memory) |
| Boolean indexing | Boolean `ndarray` mask | 1D array of matching elements | Copy on read |
| Fancy indexing | Integer lists or `ndarray`s | Matches the broadcast shape of the index arrays | Copy on read |

A frequent exam pitfall is confusing `mat[[0, 2], [1, 3]]` with `mat[0:3:2, 1:4:2]`: the first uses fancy indexing and extracts only two elements `(0, 1)` and `(2, 3)` with shape `(2,)`, whereas the second uses basic slicing and extracts the `2x2` view containing all four intersections.
