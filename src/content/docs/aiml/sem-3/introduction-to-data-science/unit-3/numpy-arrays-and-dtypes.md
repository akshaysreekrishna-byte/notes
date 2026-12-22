---
title: "NumPy Arrays and Data Types"
description: "How NumPy ndarrays differ from Python lists, how arrays are created, and how numerical dtypes and type conversions work."
---

**NumPy (Numerical Python)** provides the `ndarray`, a homogeneous multi-dimensional array object designed for fast numerical computing in Python. While a Python `list` stores references to arbitrary Python objects scattered across memory, a NumPy array packs values of a single fixed type into one contiguous memory block, enabling C-speed arithmetic without per-element type checks.

:::note[Definition]
A NumPy **`ndarray`** is a fixed-size, homogeneous N-dimensional array in which every element has the same data type (`dtype`) and occupies the same number of bytes in contiguous memory.
:::

## Python lists versus NumPy arrays

Python lists are flexible general-purpose containers, whereas NumPy arrays trade arbitrary element mixing for compact storage and fast numerical operations. Because every element in an `ndarray` shares one type, vectorized operations run in compiled C loops rather than Python bytecode loops.

| Feature | Python `list` | NumPy `ndarray` |
|---|---|---|
| Data type consistency | Heterogeneous: elements can mix strings, integers, and floats | Homogeneous: every element shares one `dtype` |
| Memory efficiency | High overhead: stores pointers to separate Python objects | Compact: stores raw values in a contiguous buffer |
| Performance | Slower for numerical loops due to runtime type checking | Fast: executes compiled C loops over packed data |
| Operations | `+` concatenates lists; `*` repeats elements | `+` and `*` perform elementwise arithmetic |
| Functionality | Basic sequence methods (`append`, `sort`, `pop`) | Scientific routines for linear algebra, statistics, and reshaping |

## Creating and inspecting NumPy arrays

You create an array by passing a Python sequence to `np.array()`, optionally fixing its type with `dtype`, or by generating values directly with `np.arange(start, stop, step)`. In `np.arange()`, `stop` is required and exclusive, while `start` defaults to `0` and `step` defaults to `1`. One-dimensional arrays are commonly called **vectors**.

```python
import numpy as np

v = np.arange(1, 10, 2)           # [1 3 5 7 9], stop=10 is excluded
print(type(v), v.dtype, v.shape)  # <class 'numpy.ndarray'> int64 (5,)

m = np.array([[5, 6], [7, 8]], dtype=np.int32)
print(m[0, 1], m[1, 0])           # 6 7 (row, column indexing)
```

For quick initialization, NumPy provides placeholder constructors that allocate arrays of a requested shape: `np.zeros((3, 3))` fills with `0.0`, `np.ones((2, 2))` fills with `1.0`, `np.full((2, 2), 4)` fills with a constant `4`, `np.eye(4)` builds a $4 \times 4$ identity matrix, and `np.random.random((3, 3))` fills with uniform random floats (see [Generating Random Numbers with NumPy](../generating-random-numbers/)). Note that the faculty slides contain a syntax typo `printa([1,0])` on 2D element selection; the valid call is `print(a[1, 0])`. Advanced indexing and range slicing are covered in [Slicing, Boolean, and Fancy Indexing](../numpy-slicing-and-indexing/), and changing dimensions is covered in [Manipulating Array Shapes, Stacking, and Partitioning](../manipulating-array-shapes/).

## Numerical data types and `dtype` objects

Every `ndarray` carries a `numpy.dtype` instance describing how bytes in its buffer are interpreted. NumPy supports Boolean (`bool`, storing `True` or `False`), signed integers (`int8` from $-128$ to $127$, `int16` from $-32768$ to $32767$, `int32` from $-2^{31}$ to $2^{31}-1$, `int64` from $-2^{63}$ to $2^{63}-1$, and platform integer `int_`, misprinted as `inti` in the slides), unsigned integers (`uint8` from $0$ to $255$, `uint16` from $0$ to $65535$, `uint32` to $2^{32}-1$, `uint64` to $2^{64}-1$), floating-point numbers (`float16` half precision, `float32` single precision, `float64` double precision), and complex numbers (`complex64` with two 32-bit floats and `complex128` with two 64-bit floats).

Each type has a matching scalar conversion function such as `np.float64(21)` returning `21.0`, `np.int8(21.0)` returning `21` (slide 14 erroneously prints `42`), `np.bool_(21)` returning `True`, `np.bool_(0)` returning `False`, and `np.float64(True)` returning `1.0`. Modern NumPy (1.24+) removed the deprecated aliases `np.bool`, `np.int`, and `np.float`, so use `np.bool_`, `np.int_`, `np.float64`, or Python built-ins. Complex numbers created via `c = complex(42, 1)` expose `c.real` (`42.0`) and `c.imag` (`1.0`), and trying to convert a complex value to an integer such as `np.int_(42.0 + 1.j)` raises `TypeError`.

For backward compatibility with Numeric, `dtype` also accepts single-character codes and exposes metadata attributes:

- **`itemsize`:** returns the byte width of one element, so an `int64` array reports `a.dtype.itemsize == 8`.
- **Character codes:** `'i'` denotes signed integer, `'u'` unsigned integer, `'f'` single-precision float (`float32`), `'d'` double-precision float (`float64`), `'b'` Boolean, `'D'` complex (`complex128`), `'S'` byte string, `'U'` Unicode string, and `'V'` void.
- **`dtype` constructors and attributes:** `np.dtype(float)` and `np.dtype('d')` both produce `float64`, while `np.dtype('f')` produces `float32`; for an array `var2` of type `float64`, `var2.dtype.char` is `'d'` and `var2.dtype.type` is `<class 'numpy.float64'>`.

## Changing data types with `astype()` and `tolist()`

Because an array's buffer has a fixed element width, converting an array's type allocates a new array with `astype()`, whereas `tolist()` exports the data back into standard nested Python lists.

### Worked example: type conversion and memory footprint

Suppose you have an integer grid `arr = np.arange(1, 10)` on a 64-bit system (`dtype='int64'`, `itemsize=8`, total buffer $9 \times 8 = 72\text{ bytes}$). Calling `arr_f = arr.astype(float)` produces a new `float64` array `[1., 2., 3., 4., 5., 6., 7., 8., 9.]` without altering `arr` (see [NumPy Views and Copies](../numpy-views-and-copies/)). Downcasting via `arr_i8 = arr.astype(np.int8)` cuts the buffer to $9 \times 1 = 9\text{ bytes}$, while `arr.tolist()` converts it to `[1, 2, 3, 4, 5, 6, 7, 8, 9]`.

:::caution[Common mistake]
Writing `arr.astype(float)` without reassigning its return value leaves `arr` unchanged, because `astype()` always returns a new array copy. Likewise, forgetting that `np.arange(1, 10)` excludes `10` or attempting `np.int_(42.0 + 1.j)` causes off-by-one bugs or a `TypeError`.
:::
