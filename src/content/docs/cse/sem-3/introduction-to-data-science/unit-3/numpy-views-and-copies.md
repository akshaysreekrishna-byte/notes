---
title: "NumPy Views and Copies"
description: "How NumPy views share memory with an existing array, how copies allocate separate memory, and how to test for shared storage."
---

A NumPy array stores its elements in a contiguous data buffer alongside metadata such as shape and strides. A **view** (a shallow copy) is a new `ndarray` object with its own metadata that points to the original data buffer, whereas a **copy** (a deep copy) allocates a separate buffer and duplicates the elements. Sharing memory makes views fast and memory-efficient on large datasets, but it also introduces mutation side effects: modifying elements through a view alters the original array, while modifying a copy leaves the original untouched.

## Creating and detecting views and copies

Call `.view()` to force a view and `.copy()` to guarantee an independent copy. Two checks reveal whether an array owns its data: `.base` returns `None` when an array owns its buffer and returns the underlying array when it does not, while `np.shares_memory(a, b)` tests directly whether two arrays overlap in memory.

```python
import numpy as np

a = np.array([10, 20, 30, 40])
v = a.view()
c = a.copy()

v[0] = 99
c[1] = 88

print(a)                       # [99 20 30 40]
print(v.base is a, c.base)     # True None
print(np.shares_memory(a, v))  # True
print(np.shares_memory(a, c))  # False
```

## When operations return views or copies

Basic slicing returns a view, whereas boolean and fancy indexing always return a copy (see [Slicing, Boolean, and Fancy Indexing](../numpy-slicing-and-indexing/) for the indexing syntax). Shape-changing operations (covered in [Manipulating Array Shapes](../manipulating-array-shapes/)) follow memory contiguity: `.reshape()` returns a view whenever a new stride layout can represent the target shape without moving data, and falls back to a copy when the source array is non-contiguous, such as a transposed array.

:::caution[Common mistake]
Assuming a slice or `.reshape()` result is independent and mutating it in place. Always call `.copy()` before modifying an extracted subset if the original array must stay unchanged.
:::
