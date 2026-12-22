---
title: "NumPy Views and Copies"
description: "How NumPy assignment, shallow views, and deep copies differ in memory sharing, object identity, and mutation behavior."
---

When duplicating a NumPy array, Python either binds a second name to the same object, creates a **view** (a shallow copy sharing the underlying data buffer), or allocates a **copy** (a deep copy in a separate memory location). Knowing which mechanism is in use matters because views avoid allocating extra space and run faster than copies, whereas copies isolate data so edits to one array do not corrupt another. Operations covered in [Manipulating Array Shapes, Stacking, and Partitioning](../manipulating-array-shapes/) and [Slicing, Boolean, and Fancy Indexing](../numpy-slicing-and-indexing/) also rely on these memory semantics.

## Assignment, views, and copies

Assignment, `view()`, and `copy()` differ in whether they create a new Python wrapper object (checked with `id()`), allocate separate element storage, and propagate mutations.

| Mechanism | Object `id()` | Data memory | Mutation side effects |
|---|---|---|---|
| Assignment (`b = a`) | Identical to original | Same array object | Edits affect both names |
| View (`a.view()`) | Different wrapper `id()` | Shared memory buffer | Edits in either affect both |
| Copy (`a.copy()`) | Different array `id()` | Separate memory block | Edits stay isolated |

## Concrete example

Creating a $2 \times 2$ array and deriving an alias, a deep copy, and a view shows how modifying the second row propagates to the alias and the view while leaving the deep copy unchanged.

```python
import numpy as np

arr = np.arange(1, 5).reshape(2, 2)
arr_no_copy = arr         # Same object id and same data
arr_copy = arr.copy()     # Different id, independent memory
arr_view = arr.view()     # Different wrapper id, shared buffer

print(id(arr) == id(arr_no_copy))  # True
print(id(arr) == id(arr_copy))     # False
print(id(arr) == id(arr_view))     # False

arr[1] = [99, 89]
print(arr_view)  # [[ 1  2] [99 89]]
print(arr_copy)  # [[1 2] [3 4]]
```

Because `arr_view` points to the same memory buffer as `arr`, its second row updates to `[99, 89]`, whereas `arr_copy` retains `[[1, 2], [3, 4]]`.
