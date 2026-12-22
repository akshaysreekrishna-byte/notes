---
title: "Broadcasting Arrays"
description: "How NumPy performs vectorized elementwise arithmetic across arrays and scalars of compatible shapes."
---

Python lists do not support direct elementwise arithmetic: adding two lists concatenates them, and multiplying a list by an integer repeats it, forcing programmers to write slow explicit loops. NumPy solves this with **vectorized operations** and **broadcasting**, applying binary arithmetic operators (`+`, `-`, `*`) element by element across arrays without Python-level loops.

:::note[Definition]
**Broadcasting** is NumPy's mechanism for performing elementwise arithmetic on arrays of different shapes by virtually stretching dimensions of size `1` (or missing leading dimensions) to match the larger shape without copying memory.
:::

## Shape compatibility rules

When combining two arrays, NumPy compares their `shape` tuples from the trailing (rightmost) dimension to the leading dimension. Two dimensions are compatible when they are equal or when one of them is `1`; if an array has fewer dimensions, NumPy pads its shape with leading `1`s. When neither condition holds, NumPy raises a `ValueError` instead of guessing, and you must adjust dimensions using [Manipulating Array Shapes, Stacking, and Partitioning](../manipulating-array-shapes/).

## Elementwise and scalar arithmetic

With two $2 \times 2$ arrays `arr1` and `arr2`, binary operators act elementwise rather than performing matrix multiplication. Adding or multiplying a scalar broadcasts the scalar across every position in the array.

```python
import numpy as np

arr1 = np.arange(1, 5).reshape(2, 2)  # [[1, 2], [3, 4]]
arr2 = np.arange(5, 9).reshape(2, 2)  # [[5, 6], [7, 8]]

print(arr1 + arr2)  # [[6, 8], [10, 12]]
print(arr1 * arr2)  # [[5, 12], [21, 32]]
print(arr1 + 3)     # [[4, 5], [6, 7]]
print(arr1 * 3)     # [[3, 6], [9, 12]]
```

:::caution[Common mistake]
Writing `arr1 * arr2` computes elementwise (Hadamard) multiplication, not linear-algebra matrix multiplication; use `arr1 @ arr2` or `np.dot(arr1, arr2)` for matrix products.
:::
