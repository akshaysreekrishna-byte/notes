---
title: "Manipulating Array Shapes"
description: "Reshaping, transposing, adding or removing axes, stacking, and splitting NumPy arrays."
---

Raw datasets rarely arrive in the exact layout a calculation needs. A sensor reading might come in as a flat 1D stream when a model expects a 2D matrix of samples and features, or two separate feature vectors might need to be joined column by column. Every NumPy `ndarray` stores its element count and axis lengths in its `shape` tuple (see [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/)). Manipulating shapes lets you reorganize axes, combine arrays, and partition data into batches without manually copying elements in Python loops.

## Reshaping, resizing, and flattening

To change the dimensions of an array without altering its data, use `reshape`. The total number of elements before and after reshaping must match, and you can pass `-1` for at most one dimension so NumPy computes its size from the remaining axes. When you actually want to change the total element count, `resize` comes in two distinct forms: `np.resize(arr, new_shape)` returns a new array that repeats elements cyclically if the new shape is larger, whereas the in-place method `arr.resize(new_shape)` mutates `arr` directly and pads extra positions with zeros (truncating elements if the new shape is smaller).

```python
import numpy as np

a = np.arange(6)                 # array([0, 1, 2, 3, 4, 5]), shape (6,)
print(a.reshape(2, 3))           # [[0 1 2], [3 4 5]]
print(a.reshape(3, -1))          # [[0 1], [2 3], [4 5]] (infers 2 columns)
print(np.resize(a, (2, 4)))      # [[0 1 2 3], [4 5 0 1]] (repeats elements)

b = np.array([[1, 2], [3, 4]])
print(b.ravel())                 # array([1, 2, 3, 4])
print(b.flatten())               # array([1, 2, 3, 4])
```

Both `ravel` and `flatten` collapse a multi-dimensional array into a 1D array in row-major order by default. The difference lies in memory sharing: `ravel` returns a view of the original data whenever the memory layout allows it, while `flatten` always allocates an independent copy (for the full rules on when arrays share memory, see [NumPy Views and Copies](../numpy-views-and-copies/)).

## Transposing and adjusting axes

Matrix algebra and neural network layers frequently require swapping rows and columns or inserting singleton axes before [Broadcasting Arrays](../numpy-broadcasting/). For a 2D matrix, `.T` or `np.transpose(arr)` flips rows into columns; for higher-dimensional arrays, `.T` reverses all axes, while `transpose` accepts a tuple specifying the exact axis permutation. When you only need to exchange two axes without listing every axis in order, `np.swapaxes(arr, axis1, axis2)` exchanges those two dimensions directly.

```python
c = np.array([[1, 2, 3], [4, 5, 6]])   # shape (2, 3)
print(c.T)                             # [[1 4], [2 5], [3 6]], shape (3, 2)
print(np.swapaxes(c, 0, 1).shape)      # (3, 2)

v = np.array([10, 20, 30])             # shape (3,)
print(v[:, np.newaxis])                # [[10], [20], [30]], shape (3, 1)
print(np.expand_dims(v, axis=0).shape) # (1, 3)

s = np.array([[[5], [6]]])             # shape (1, 2, 1)
print(np.squeeze(s))                   # array([5, 6]), shape (2,)
```

Inserting a length-1 axis with `np.newaxis` (an alias for `None` inside indexing brackets) or `np.expand_dims(arr, axis)` turns a 1D vector into a row or column matrix. Conversely, `np.squeeze(arr)` strips out axes of length 1; you can also pass an explicit `axis` argument to `squeeze` so only a specific singleton dimension is dropped.

## Stacking arrays together

Combining multiple arrays into one larger array depends on whether you want to join along an existing axis or create a brand-new axis. The general function `np.concatenate((a, b), axis=k)` joins arrays along an existing axis `k`, so all other axis lengths must already match. In contrast, `np.stack((a, b), axis=k)` inserts a new axis of length equal to the number of input arrays, requiring every input array to have the exact same shape.

| Function | Behavior | Result for two `(3,)` arrays |
|---|---|---|
| `np.concatenate` | Joins along an existing axis | Shape `(6,)` when `axis=0` |
| `np.stack` | Joins along a newly inserted axis | Shape `(2, 3)` when `axis=0` |
| `np.vstack` | Stacks vertically along axis 0 (treats 1D inputs as rows) | Shape `(2, 3)` |
| `np.hstack` | Stacks horizontally (axis 0 for 1D, axis 1 for 2D+) | Shape `(6,)` |
| `np.dstack` | Stacks depth-wise along axis 2 | Shape `(1, 3, 2)` |
| `np.column_stack` | Stacks 1D arrays as columns of a 2D array | Shape `(3, 2)` |

Note that older NumPy 1.x codebases sometimes use `np.row_stack` as an alias for `np.vstack`; it was removed in NumPy 2.0 in favor of `np.vstack`.

```python
x = np.array([1, 2])
y = np.array([3, 4])
print(np.vstack((x, y)))         # [[1 2], [3 4]]
print(np.column_stack((x, y)))   # [[1 3], [2 4]]
print(np.hstack((x, y)))         # [1 2 3 4]
```

## Partitioning arrays into sub-arrays

Splitting reverses stacking by dividing an array into a list of sub-arrays along a chosen axis. The base function `np.split(arr, indices_or_sections, axis=0)` divides an array either into equal parts (when given an integer) or at explicit boundary indices (when given a sorted list of cut points). Three convenience wrappers fix the axis for you: `vsplit` splits rows (`axis=0`), `hsplit` splits columns (`axis=1`), and `dsplit` splits along the third axis (`axis=2`).

```python
m = np.arange(8).reshape(2, 4)   # [[0 1 2 3], [4 5 6 7]]
left, right = np.hsplit(m, 2)    # each has shape (2, 2): [[0 1], [4 5]] and [[2 3], [6 7]]
top, bottom = np.vsplit(m, 2)    # each has shape (1, 4): [[0 1 2 3]] and [[4 5 6 7]]

u = np.arange(5)                 # [0 1 2 3 4]
print([p.tolist() for p in np.array_split(u, 3)])  # [[0, 1], [2, 3], [4]]
```

When an integer divisor does not evenly divide the target axis length, `np.split` raises a `ValueError`. In that case, `np.array_split` distributes any remainder across the leading chunks—for an array of length $N$ split into $k$ sections, the first $N \bmod k$ chunks receive one extra element.

:::caution[Common mistake]
Two shape errors cost marks frequently on exams. First, calling `.T` on a 1D array of shape `(n,)` returns the same `(n,)` array instead of a `(n, 1)` column vector; use `arr[:, np.newaxis]` or `arr.reshape(-1, 1)` instead. Second, calling `np.split` on an axis whose length is not divisible by the number of sections raises `ValueError`; use `np.array_split` when uneven chunks are acceptable.
:::
