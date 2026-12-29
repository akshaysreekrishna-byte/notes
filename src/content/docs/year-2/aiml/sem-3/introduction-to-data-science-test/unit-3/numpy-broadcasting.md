---
title: "Broadcasting Arrays"
description: "How NumPy performs vectorized arithmetic across scalars and arrays with compatible shapes."
---

Python lists do not support vectorized arithmetic: adding two lists concatenates them, and multiplying by an integer repeats them. NumPy solves this with **broadcasting**, applying binary operators (`+`, `-`, `*`, `/`) elementwise without slow Python loops. When operand shapes differ, NumPy virtually stretches size-`1` dimensions to match.

:::note[Definition]
**Broadcasting** applies elementwise binary operations across arrays of different, compatible shapes by virtually expanding size-`1` or missing leading dimensions without copying data.
:::

## Shape compatibility rules

When evaluating an operation between two arrays, NumPy aligns their shapes from right to left (trailing dimension first). Two dimensions are compatible when they satisfy either of two conditions:

1. **Equal sizes:** both dimensions have the exact same length along that axis.
2. **Unit dimension:** one of the dimensions has length `1`, which NumPy stretches to match the other array's size.

If one array has fewer dimensions than the other, NumPy pads its shape on the left with `1`s until both shapes have the same rank. Operations that reshape or combine arrays explicitly are covered under [manipulating array shapes](../manipulating-array-shapes/).

## Worked example with scalars and arrays

The script below creates two 2x2 arrays using `arange()` and `reshape()`, then performs elementwise addition and multiplication between arrays and with the scalar `3`.

```python title="broadcasting.py"
import numpy as np

arr1 = np.arange(1, 5).reshape(2, 2)
arr2 = np.arange(5, 9).reshape(2, 2)

print("arr1 + arr2:\n", arr1 + arr2, sep="")
print("arr1 * arr2:\n", arr1 * arr2, sep="")
print("arr1 + 3:\n", arr1 + 3, sep="")
print("arr1 * 3:\n", arr1 * 3, sep="")
```

```text title="Output"
arr1 + arr2:
[[ 6  8]
 [10 12]]
arr1 * arr2:
[[ 5 12]
 [21 32]]
arr1 + 3:
[[4 5]
 [6 7]]
arr1 * 3:
[[ 3  6]
 [ 9 12]]
```

In `arr1 + 3`, the scalar `3` behaves as a `(1, 1)` array and broadcasts across every entry of the `(2, 2)` array `arr1`. If two trailing dimensions differ and neither equals `1` (such as `(2, 3)` and `(2,)`), NumPy raises a `ValueError`.

:::caution[Common mistake]
Do not confuse `arr1 * arr2` with matrix multiplication. The `*` operator multiplies matching positions element by element (`1 * 5 = 5`, `2 * 6 = 12`), whereas true matrix multiplication requires the `@` operator or `np.dot()`.
:::
