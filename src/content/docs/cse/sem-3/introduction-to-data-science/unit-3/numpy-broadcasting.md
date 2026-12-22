---
title: "Broadcasting Arrays"
description: "How NumPy aligns and expands array shapes automatically during element-wise arithmetic without copying data."
---

NumPy broadcasting enables element-wise arithmetic between arrays of different shapes without creating duplicate copies in memory or writing slow Python loops. Rather than manually tiling arrays with functions covered in [Manipulating Array Shapes](../manipulating-array-shapes/), NumPy virtually stretches smaller arrays across matching axes in compiled C code.

## The two broadcasting rules

Before running an element-wise operation, NumPy compares the `.shape` tuples of both arrays starting from the rightmost (trailing) dimension and moving left.

- **Trailing-dimension alignment and padding:** If the arrays differ in rank (`ndim`), NumPy prepends `1`s to the left of the shorter shape until both tuples have the same length.
- **Size-1 expansion and compatibility:** Two aligned dimensions are compatible when they are equal or when one of them is `1`, in which case the size-1 axis stretches virtually to match the other size.

For example, shapes `(3, 4)` and `(4,)` become `(3, 4)` and `(1, 4)`, which broadcast cleanly to `(3, 4)`. By contrast, `(3, 4)` and `(3,)` align as `(3, 4)` and `(1, 3)`, and NumPy raises a `ValueError` because `4` and `3` differ and neither is `1`.

## Scalar, 1D, and 2D examples

A scalar treats its shape as `()` and expands across every axis, while a 1D row vector stretches across every row of a 2D matrix.

```python
import numpy as np

v = np.array([1, 2, 3])          # shape (3,)
print(v + 10)                    # [11 12 13]

M = np.array([[10, 20, 30],
              [40, 50, 60]])     # shape (2, 3)
print(M + v)                     # [[11 22 33], [41 52 63]]

col = np.array([100, 200])       # shape (2,) -> incompatible with (2, 3)
# M + col raises ValueError: operands could not be broadcast together with shapes (2,3) (2,)
```

If you need to add `col` down the columns instead, insert a trailing size-1 axis so `(2, 1)` aligns with `(2, 3)`.
