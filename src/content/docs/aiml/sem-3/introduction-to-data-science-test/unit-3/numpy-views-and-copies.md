---
title: "NumPy Views and Copies"
description: "How NumPy assignment, view(), and copy() differ in memory sharing, object identity, and mutation side effects."
---

When manipulating large datasets, copying every array wastes memory and slows down execution. NumPy avoids unnecessary duplication by distinguishing between a **view** (a shallow copy that shares the original array's underlying data buffer) and a **copy** (a deep copy stored in an independent memory location). Understanding which operations share memory prevents silent bugs where modifying one array accidentally alters another.

## Assignment, view, and copy compared

Python assignment (`b = a`) creates no copy at all: both names bind to the exact same `ndarray` object. In contrast, `view()` creates a new array wrapper with its own `id()` that points to the original data buffer, while `copy()` allocates a brand-new buffer with separate data.

| Operation | Object `id()` | Memory buffer | Extra space & speed | Mutation effect |
|---|---|---|---|---|
| Assignment (`b = a`) | Same as `a` | Same buffer | Zero extra space, fastest | Changes affect both |
| Shallow copy (`a.view()`) | Different from `a` | Shared with `a` | Minimal wrapper overhead, fast | Changes affect both |
| Deep copy (`a.copy()`) | Different from `a` | Independent copy | Allocates new memory, slower | Changes stay isolated |

Operations such as [slicing](../numpy-slicing-and-indexing/) and some [shape transformations](../manipulating-array-shapes/) return views rather than copies. Call `.copy()` explicitly whenever you need to mutate a derived array safely.

## Worked example with id() and mutation

The script below creates an assignment alias, a shallow view, and a deep copy from a 2x2 array, compares their Python `id()` values, and mutates the second row of the original array.

```python title="views_and_copies.py"
import numpy as np

arr = np.arange(1, 5).reshape(2, 2)
arr_no_copy = arr          # assignment: no copy
arr_view = arr.view()      # shallow copy: shared data buffer
arr_copy = arr.copy()      # deep copy: separate data buffer

print("Same id (assignment):", id(arr_no_copy) == id(arr))
print("Same id (view):      ", id(arr_view) == id(arr))
print("Same id (copy):      ", id(arr_copy) == id(arr))

arr[1] = [99, 89]
print("arr_view:\n", arr_view, sep="")
print("arr_copy:\n", arr_copy, sep="")
```

```text title="Output"
Same id (assignment): True
Same id (view):       False
Same id (copy):       False
arr_view:
[[ 1  2]
 [99 89]]
arr_copy:
[[1 2]
 [3 4]]
```

Because `arr_view` shares its memory buffer with `arr`, updating `arr[1]` immediately changes `arr_view` even though `id(arr_view) != id(arr)`. Meanwhile, `arr_copy` retains the original `[3, 4]` row in its separate memory block.

:::caution[Common mistake]
Do not rely on `id(a) != id(b)` to assume two arrays are independent. A view has a distinct Python object `id()`, yet still shares the underlying data buffer and mutates alongside the original array.
:::
