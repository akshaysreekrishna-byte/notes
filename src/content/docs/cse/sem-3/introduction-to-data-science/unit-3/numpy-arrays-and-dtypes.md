---
title: "NumPy Arrays and Data Types"
description: "How NumPy ndarrays store homogeneous data in contiguous memory, numerical dtypes, and type conversion with astype."
---

Standard Python lists can hold mixed types because each slot stores a pointer to a separate Python object scattered across memory. Following every pointer during a numerical loop adds overhead and defeats CPU cache prefetching. A NumPy array eliminates that indirection by storing elements of a single fixed type back-to-back inside one contiguous memory buffer, allowing compiled C loops to stream through data in tight registers.

:::note[Definition]
A NumPy **`ndarray`** (N-dimensional array) is a fixed-type, homogeneous multidimensional container consisting of a contiguous block of raw bytes paired with metadata describing its dimensions, element strides, and data type (`dtype`).
:::

## Array structure, attributes, and creation

Because every element in an `ndarray` shares the same byte width, NumPy locates any entry in constant time from a base address and axis strides without dereferencing object pointers. Changing how those axes are arranged after creation is covered in [Manipulating Array Shapes](../manipulating-array-shapes/), and selecting elements or sub-arrays is covered in [Slicing, Boolean, and Fancy Indexing](../numpy-slicing-and-indexing/).

```text
Python list:   [ ptr ] ---> [PyObject: 10]   (scattered in heap, mixed types)
               [ ptr ] ---> [PyObject: 20]

NumPy ndarray: [ 10 (8B) | 20 (8B) | 30 (8B) ]  +  header: shape=(3,), dtype=int64
```

Four core attributes describe any array's layout and content:

- **`ndim`:** returns the number of axes (dimensions) of the array, such as `1` for a vector or `2` for a matrix.
- **`shape`:** returns a tuple of integers giving the length along each axis, such as `(2, 3)` for two rows and three columns.
- **`size`:** returns the total number of elements in the array, equal to the product of the integers in `shape`.
- **`dtype`:** returns the data-type object specifying the exact bit width and numerical interpretation of every element.

NumPy provides several constructors depending on whether values come from existing data, fixed placeholders, or evenly spaced ranges. While `np.array` converts a Python sequence, `np.zeros` and `np.ones` pre-allocate float buffers by default, `np.arange` steps across a half-open interval `[start, stop)`, and `np.linspace` divides a closed interval `[start, stop]` into a chosen count of points.

```python
import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.ndim, a.shape, a.size, a.dtype)  # 2 (2, 3) 6 int64

z = np.zeros((2, 3))              # 2x3 float64 array of 0.0
o = np.ones(4, dtype=np.int32)    # [1 1 1 1] with int32 dtype
r = np.arange(0, 10, 2)           # [0 2 4 6 8]
s = np.linspace(0, 1, 5)          # [0.   0.25 0.5  0.75 1.  ]
```

## Numerical data types and dtype codes

Choosing an explicit `dtype` controls both memory footprint and numerical range. Every NumPy numerical type has a readable name, a corresponding scalar type class, and a compact string code pairing a kind character (`i`, `u`, `f`, `c`, `b`) with its size in bytes.

| Category | NumPy dtypes | Dtype codes | Bytes & representation |
|---|---|---|---|
| Signed integer | `int8`, `int16`, `int32`, `int64` | `'i1'`, `'i2'`, `'i4'`, `'i8'` | 1 to 8 bytes; range $-2^{n-1}$ to $2^{n-1}-1$ |
| Unsigned integer | `uint8`, `uint16`, `uint32`, `uint64` | `'u1'`, `'u2'`, `'u4'`, `'u8'` | 1 to 8 bytes; range $0$ to $2^n - 1$ |
| Floating-point | `float32`, `float64` | `'f4'`, `'f8'` | 4 bytes (~7 digits) or 8 bytes (~15 digits) |
| Complex | `complex64`, `complex128` | `'c8'`, `'c16'` | Two `float32` or two `float64` components |
| Boolean | `bool_` | `'|b1'` (char `'?'`) | 1 byte per element (`True` or `False`) |

On 64-bit platforms, Python integers default to `int64` and floating-point values default to `float64`. Dropping from `float64` to `float32` cuts memory usage in half for large matrices, while `uint8` fits pixel intensities from `0` to `255` in a single byte per channel.

## Type promotion and conversion with astype

Because an `ndarray` cannot mix types within one buffer, combining arrays or literals of different types triggers implicit **type promotion** along a safe hierarchy: `bool_` promotes to integer, integer promotes to floating-point, and floating-point promotes to complex. When two widths meet, NumPy selects a type wide enough to preserve precision; for example, adding an `int32` array and a `float32` array produces `float64`, because a 32-bit float has only 24 mantissa bits and cannot represent every 32-bit integer exactly.

Explicit conversion uses `arr.astype(new_dtype)`, which always allocates a fresh array rather than reinterpreting the existing buffer in place; the distinction between allocated copies and shared buffers is detailed in [NumPy Views and Copies](../numpy-views-and-copies/).

### Worked example: precision loss, truncation, and wrap-around

Consider converting a three-element `float64` sensor reading array `[3.141592653589793, -3.7, 300.2]` down to smaller types to save memory.

```python
import numpy as np

x = np.array([3.141592653589793, -3.7, 300.2], dtype=np.float64)
f32 = x.astype(np.float32)          # array([  3.1415927,  -3.7      , 300.2      ], dtype=float32)
i16 = x.astype(np.int16)            # array([  3,  -3, 300], dtype=int16)
u8 = i16.astype(np.uint8)           # array([  3, 253,  44], dtype=uint8)
```

Casting `x` to `float32` halves storage from 24 bytes to 12 bytes, yet rounds $\pi$ after 7 significant digits to `3.1415927`. Casting to `int16` truncates every fractional part toward zero rather than rounding to the nearest integer, turning `-3.7` into `-3`. Finally, casting `int16` to `uint8` wraps out-of-range values modulo $2^8 = 256$: `-3` wraps to $256 - 3 = 253$, and `300` wraps to $300 \bmod 256 = 44$.

:::caution[Common mistake]
NumPy does not raise an exception on integer overflow or truncation during `astype()` or fixed-width arithmetic. Adding `np.array([250], dtype=np.uint8) + np.array([10], dtype=np.uint8)` silently wraps modulo 256 to `array([4], dtype=uint8)` instead of producing `260`.
:::
