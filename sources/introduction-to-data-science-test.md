# Introduction to Data Science — Unit 3 Source Notes

Source: Attached syllabus (UNIT – III) and faculty lecture slides ("Unit-3: NumPy and pandas", Faculty: D Sai Kumar, Dept. of CSE, UCE, OU).

---

## Syllabus (UNIT – III)

**NumPy and pandas:**
Understanding NumPy arrays, NumPy array numerical data types, manipulating array shapes, The stacking of NumPy arrays, Partitioning NumPy arrays, Changing the data type of NumPy arrays, Creating NumPy views and copies, Slicing NumPy arrays, Boolean and fancy indexing, Broadcasting arrays,
Creating pandas Data Frames, understanding pandas Series, Reading and querying the Quandl data, describing pandas Data Frames, Grouping and joining pandas Data Frame, working with missing values, creating pivot tables, Dealing with dates.

**linear algebra:**
Fitting to polynomials with numpy, determinant, finding the rank of a matrix, matrix inverse using numpy, solving linear equations using numpy, decomposing a matrix using svd, eigne vectors and eigen values using numpy, generating random numbers.

---

## Section 1: Introduction & Understanding NumPy Arrays (Slides 1–12)

### Slide 2: Overview
- **NumPy (Numerical Python):** A fundamental package for scientific computing with support for large, multi-dimensional arrays and matrices, along with a collection of mathematical functions.
- **pandas:** A powerful data manipulation and analysis library that provides data structures and functions for working with structured data.

### Slide 3: Difference between Python Lists and NumPy array
Python lists and NumPy arrays are both used to store collections of elements, but they have key differences:
1. Data Type Consistency
2. Performance
3. Functionality
4. Memory Efficiency
5. Operations

### Slide 4: Understanding NumPy arrays
- NumPy arrays are a series of homogenous items. Homogenous means the array will have all the elements of the same data type.
- They allow efficient computation and manipulation of numerical data.
- You can create an array using the `array()` function with a list of items.
- Users can also fix the data type of an array.
- Possible data types are bool, int, float, long, double, and long double.

```python
# Creating an array
import numpy as np
a = np.array([2,4,6,8,10])
print(a)
# Output: [ 2 4 6 8 10]
```

### Slide 5: Creating Integer and Float Arrays
```python
# Creating an Integer Array
import numpy as np
arr = np.array([1, 2, 3, 4, 5], dtype=np.int32)
print(arr)
print("Data type:", arr.dtype)
# Output:
# [1 2 3 4 5]
# Data type: int32

# Creating a Float Array
arr = np.array([1.2, 2.3, 3.4], dtype=np.float64)
print(arr)
print("Data type:", arr.dtype)
# Output:
# [1.2 2.3 3.4]
# Data type: float64
```

### Slides 6–7: Creating Arrays with `arange()`
- Another way to create a NumPy array is with `arange()`.
- It creates an evenly spaced NumPy array.
- Three values — `start`, `stop`, and `step` — can be passed to `arange(start, [stop], step)`.
- `start` is the initial value of the range, `stop` is the last value of the range (exclusive), and `step` is the increment in that range. The `stop` parameter is compulsory.

```python
import numpy as np
arr = np.arange(1, 10, 2) # Start at 1, go up to 10 (exclusive), step size of 2
print(arr)
# Output: [1 3 5 7 9]

a = np.arange(1, 11)
print(a)
# Output: [ 1 2 3 4 5 6 7 8 9 10]
```

### Slides 8–10: Initial Placeholder Functions (`zeros`, `ones`, `full`, `eye`, `random`)
- `zeros()`: creates an array for a given dimension with all zeroes.
- `ones()`: creates an array for a given dimension with all ones.
- `full()`: generates an array with constant values.
- `eye()`: creates an identity matrix.
- `random()`: creates an array with any given dimension filled with random values.

```python
import numpy as np
p = np.zeros((3,3))
print(p)
# Output:
# [[0. 0. 0.]
#  [0. 0. 0.]
#  [0. 0. 0.]]

q = np.ones((2,2))
print(q)
# Output:
# [[1. 1.]
#  [1. 1.]]

r = np.full((2,2), 4)
print(r)
# Output:
# [[4 4]
#  [4 4]]

s = np.eye(4)
print(s)
# Output:
# [[1. 0. 0. 0.]
#  [0. 1. 0. 0.]
#  [0. 0. 1. 0.]
#  [0. 0. 0. 1.]]

t = np.random.random((3,3))
print(t)
# Output:
# [[0.16681892 0.00398631 0.61954178]
#  [0.52461924 0.30234715 0.58848138]
#  [0.75172385 0.17752708 0.12665832]]
```

### Slide 11: Checking Type, Data Type, Shape, and 1D Vectors
```python
a = np.arange(1, 11)
print(a)        # [ 1 2 3 4 5 6 7 8 9 10]
print(type(a))  # <class 'numpy.ndarray'>
print(a.dtype)  # int64
print(a.shape)  # (10,)
```
- One-dimensional NumPy arrays are also known as vectors.

### Slide 12: Selecting Array Elements
2x2 matrix example (`[[0,0], [0,1]]` and `[[1,0], [1,1]]`):
```python
a = np.array([[5,6],[7,8]])
print(a)
# [[5 6]
#  [7 8]]
print(a[0,0])  # 5
print(a[0,1])  # 6
print(a[1,0])  # 7  (note: slide had typo `printa([1,0])`)
print(a[1,1])  # 8  (note: slide had typo `printa([1,1])`)
```

---

## Section 2: NumPy Array Numerical Data Types & `dtype` (Slides 13–21)

### Slide 13: Numerical Data Types Table
Python/NumPy offers three categories of numerical data types: integer, float, and complex (plus bool).

| Data Type | Details |
|---|---|
| `bool` | Boolean type that stores a bit and takes `True` or `False` values. |
| `inti` (slide typo for `int_`) | Platform integers can be either `int32` or `int64`. |
| `int8` | Byte store values range from -128 to 127. |
| `int16` | Stores integers ranging from -32768 to 32767. |
| `int32` | Stores integers ranging from $-2^{31}$ to $2^{31}-1$. |
| `int64` | Stores integers ranging from $-2^{63}$ to $2^{63}-1$. |
| `uint8` | Stores unsigned integers ranging from 0 to 255. |
| `uint16` | Stores unsigned integers ranging from 0 to 65535. |
| `uint32` | Stores unsigned integers ranging from 0 to $2^{32}-1$. |
| `uint64` | Stores unsigned integers ranging from 0 to $2^{64}-1$. |
| `float16` | Half-precision float; sign bit with 5 bits exponent and 10 bits mantissa. |
| `float32` | Single-precision float; sign bit with 8 bits exponent and 23 bits mantissa. |
| `float64` or `float` | Double-precision float; sign bit with 11 bits exponent and 52 bits mantissa. |
| `complex64` | Complex number stores two 32-bit floats: real and imaginary number. |
| `complex128` or `complex` | Complex number stores two 64-bit floats: real and imaginary number. |

### Slides 14–16: Conversion Functions & Complex Numbers
- For each data type, there exists a matching conversion function:
  - `np.float64(21)` -> `21.0`
  - `np.int8(21.0)` -> `21` (Note: slide 14 mistakenly printed `Output: 42`)
  - `np.bool(21)` -> `True`, `np.bool(0)` -> `False`, `np.bool(21.0)` -> `True` (Note: `np.bool` / `np.float` / `np.int` aliases were removed in NumPy 1.24+; use `np.bool_` / `np.float64` / `np.int_` or built-ins)
  - `np.float(True)` -> `1.0`, `np.float(False)` -> `0.0`
- Optional `dtype` argument: `arr = np.arange(1, 11, dtype=np.float32)` -> `[ 1. 2. 3. 4. 5. 6. 7. 8. 9. 10.]`.
- Cannot convert complex numbers to integers: `np.int(42.0 + 1.j)` raises `TypeError: can't convert complex to int`.
- Complex numbers: `c = complex(42, 1)` -> `(42+1j)`; `c.real, c.imag` -> `42.0 1.0`.

### Slides 17–21: `dtype` Objects, Character Codes, Constructors, Attributes
- `dtype` objects are instances of `numpy.dtype`:
  - `a = np.array([2,4,6,8,10])`; `a.dtype` -> `'int64'`; `a.dtype.itemsize` -> `8` (size in bytes).
- Character codes (for backward compatibility with Numeric, predecessor of NumPy):
  - Integer: `i`
  - Unsigned integer: `u`
  - Single-precision float: `f`
  - Double-precision float: `d`
  - Bool: `b`
  - Complex: `D`
  - String: `S`
  - Unicode: `U`
  - Void: `V`
- Examples with character codes:
  - `np.arange(1, 11, dtype='f')` -> `[ 1., 2., 3., 4., 5., 6., 7., 8., 9., 10.]`
  - `np.arange(1, 6, dtype='D')` -> `[1.+0.j, 2.+0.j, 3.+0.j, 4.+0.j, 5.+0.j]`
- `dtype` constructors:
  - `np.dtype(float)` -> `float64`
  - `np.dtype('f')` -> `float32`
  - `np.dtype('d')` -> `float64`
- `dtype` attributes:
  - `var2 = np.array([1,2,3], dtype='float64')`
  - `var2.dtype.char` -> `'d'`
  - `var2.dtype.type` -> `<class 'numpy.float64'>`

---

## Section 3: Manipulating Array Shapes, Stacking, and Partitioning (Slides 22–33)

### Slides 22–24: Manipulating Array Shapes
- `reshape()`: changes the shape of the array (returns reshaped view/array):
  - `arr = np.arange(12)` -> `[ 0 1 2 3 4 5 6 7 8 9 10 11]`
  - `arr.reshape(4,3)` -> 4x3 array; `arr.reshape(3,4)` -> 3x4 array.
- `flatten()` vs `ravel()`:
  - Both transform an n-dimensional array into a 1D array (`arr = np.arange(1,10).reshape(3,3)` -> `[1 2 3 4 5 6 7 8 9]`).
  - `flatten()` returns an independent copy (actual array); `ravel()` returns a reference (view) to the original array. `ravel()` is faster because it does not occupy extra memory.
- `transpose()`: transposes a 2D matrix (converts rows into columns and columns into rows):
  - `arr.transpose()` on `[[1,2,3],[4,5,6],[7,8,9]]` -> `[[1,4,7],[2,5,8],[3,6,9]]`.
- `resize()`: similar to `reshape()`, but changes the shape of the original array in-place:
  - `arr.resize(1,9)` -> `arr` becomes `[[1 2 3 4 5 6 7 8 9]]`.

### Slides 25–30: Stacking of NumPy Arrays
Given `arr1 = np.arange(1,10).reshape(3,3)` and `arr2 = 2*arr1`:
- **Horizontal stacking:** `np.hstack((arr1, arr2))` or `np.concatenate((arr1, arr2), axis=1)` -> 3x6 array:
  ```
  [[ 1  2  3  2  4  6]
   [ 4  5  6  8 10 12]
   [ 7  8  9 14 16 18]]
  ```
- **Vertical stacking:** `np.vstack((arr1, arr2))` or `np.concatenate((arr1, arr2), axis=0)` -> 6x3 array.
- **Depth stacking:** `np.dstack((arr1, arr2))` joins along a third axis (depth) -> shape `(3, 3, 2)`.
- **Column stacking:** stacks 1D arrays as columns into a 2D array:
  - `arr1 = np.arange(4,7)` (`[4, 5, 6]`), `arr2 = 2 * arr1` (`[8, 10, 12]`)
  - `np.column_stack((arr1, arr2))` -> `[[4, 8], [5, 10], [6, 12]]`.
- **Row stacking:** stacks 1D arrays as rows into a 2D array:
  - `np.row_stack((arr1, arr2))` -> `[[4, 5, 6], [8, 10, 12]]`.

### Slides 31–33: Partitioning (Splitting) NumPy Arrays
Given `arr = np.arange(1,10).reshape(3,3)`:
- **Horizontal splitting:** `np.hsplit(arr, 3)` or `np.split(arr, 3, axis=1)` divides into 3 equal column sub-arrays:
  `[array([[1],[4],[7]]), array([[2],[5],[8]]), array([[3],[6],[9]])]`.
- **Vertical splitting:** `np.vsplit(arr, 3)` or `np.split(arr, 3, axis=0)` divides into 3 equal row sub-arrays:
  `[array([[1, 2, 3]]), array([[4, 5, 6]]), array([[7, 8, 9]])]`.
- Also mentions depth-wise splitting (`dsplit`) and specifying custom split locations.

---

## Section 4: Changing Data Type & `tolist()` (Slides 34–35)

### Slides 34–35: `astype()` and `tolist()`
- `astype()`: converts the data type of an array:
  - `arr = np.arange(1,10).reshape(3,3)` (dtype `int32` on 32-bit/Windows or `int64` on 64-bit Unix)
  - `arr = arr.astype(float)` -> `[[1. 2. 3.], [4. 5. 6.], [7. 8. 9.]]`, dtype `float64`.
- `tolist()`: converts a NumPy array into a Python list:
  - `arr = np.arange(1,10)`; `list1 = arr.tolist()` -> `[1, 2, 3, 4, 5, 6, 7, 8, 9]`.

---

## Section 5: Creating NumPy Views and Copies (Slides 36–39)

### Slides 36–39: Views vs Copies
- A copy stores the array in another memory location (deep copy); a view uses the same memory content (shallow copy / original base array).
- Key properties:
  1. Modifications in a view affect the original data, whereas modifications in a copy do not affect the original array.
  2. Views use shared memory.
  3. Copies require extra space and are slower than views.
- Worked example:
  ```python
  arr = np.arange(1,5).reshape(2,2)
  arr_no_copy = arr         # assignment (same object id)
  arr_copy = arr.copy()     # deep copy (different id)
  arr_view = arr.view()     # shallow copy / view (different wrapper id, shared buffer)
  arr[1] = [99, 89]
  # arr_view reflects [[1, 2], [99, 89]]
  # arr_copy remains [[1, 2], [3, 4]]
  ```

---

## Section 6: Slicing, Boolean, and Fancy Indexing (Slides 40–44)

### Slides 40–42: Slicing NumPy Arrays
- Indexing selects a single value; slicing selects multiple values using `start:stop:step`.
- Negative indexing starts from the right at `-1` (for a 10-element array `[0..9]`, indices are `0..9` and `-10..-1`).
- Examples on `arr = np.arange(0, 10)`:
  - `arr[3:6]` -> `[3, 4, 5]`
  - `arr[3:]` -> `array([3, 4, 5, 6, 7, 8, 9])`
  - `arr[-3:]` -> `array([7, 8, 9])`
  - `arr[2:7:2]` -> `array([2, 4, 6])`

### Slides 43–44: Boolean and Fancy Indexing
- **Boolean indexing:** uses a Boolean expression inside `[]` to filter elements where the condition is `True`:
  - `arr = np.arange(21, 41, 2)` -> `[21 23 25 27 29 31 33 35 37 39]`
  - `arr[arr > 30]` -> `[31 33 35 37 39]`
- **Fancy indexing:** selects elements using an array/list of indices, supporting multi-dimensional arrays:
  - `arr = np.arange(1, 21).reshape(5, 4)`
  - `arr[[1, 2]]` selects rows at index 1 and 2 (`[[5, 6, 7, 8], [9, 10, 11, 12]]`)
  - `arr[[2, 3]]` selects rows at index 2 and 3 (`[[9, 10, 11, 12], [13, 14, 15, 16]]`)

---

## Section 7: Broadcasting Arrays (Slides 45–46)

### Slides 45–46: Broadcasting
- Python lists do not support direct vectorized arithmetic; NumPy provides fast vectorized operations.
- Broadcasting applies binary functions (addition, subtraction, multiplication) across arrays of compatible shapes.
- Examples with `arr1 = np.arange(1,5).reshape(2,2)` (`[[1,2],[3,4]]`) and `arr2 = np.arange(5,9).reshape(2,2)` (`[[5,6],[7,8]]`):
  - `arr1 + arr2` -> `[[6, 8], [10, 12]]`
  - `arr1 * arr2` -> `[[5, 12], [21, 32]]`
  - `arr1 + 3` -> `[[4, 5], [6, 7]]`
  - `arr1 * 3` -> `[[3, 6], [9, 12]]`

---

## Section 8: pandas Series and DataFrames, Describing DataFrames (Slides 47–64)

### Slides 47–51: Creating pandas DataFrames
- Designed for tabular/panel data: string, numeric, datetime, and time-series data.
- Core structures: `DataFrame` (2D labeled, indexed grid of rows and columns with heterogeneous column types) and `Series`.
- Capabilities: grouping, joining, missing values, pivot tables, dates.
- Creating DataFrames:
  - Empty DataFrame: `df = pd.DataFrame()`
  - From dict of lists: `data = {'Name': ['Vijay', 'Sundar', 'Satyam', 'Indira'], 'Age': [23, 45, 46, 52]}`; `df = pd.DataFrame(data)`
  - From list of dicts: `data = [{'Name': 'Vijay', 'Age': 23}, {'Name': 'Sundar', 'Age': 25}, {'Name': 'Shankar', 'Age': 26}]`; `df = pd.DataFrame(data, columns=['Name', 'Age'])`
  - From list of tuples: `data = [('Vijay', 23), ('Sundar', 45), ('Satyam', 46), ('Indira', 52)]`; `df = pd.DataFrame(data, columns=['Name', 'Age'])` (Note: slide 51 output mistakenly showed `Shankar` for row 2).

### Slides 52–60: Understanding pandas Series & DataFrame Inspection
- A `Series` is a 1D sequential labeled/indexed data structure (and represents a single column of a DataFrame).
- Creating a Series:
  - From dictionary: `pd.Series({0: 'Ajay', 1: 'Jay', 2: 'Vijay'})` (`dtype: object`)
  - From NumPy array: `pd.Series(np.array([51, 65, 48, 59, 68]))` (`dtype: int64`)
  - From scalar value: `pd.Series(10, index=[0, 1, 2, 3, 4, 5])` (`dtype: int64`)
  - From DataFrame column: `df = pd.read_csv("WHO_first9cols.csv")`; `country_series = df['Country']` -> type `pandas.core.series.Series`.
- DataFrame properties on `WHO_first9cols.csv`:
  - `df.shape` -> `(202, 9)`
  - `df.columns` -> `Index(['Country', 'CountryID', 'Continent', 'Adolescent fertility rate (%)', 'Adult literacy rate (%)', 'Gross national income per capita (PPP international $)', 'Net primary school enrolment ratio female (%)', 'Net primary school enrolment ratio male (%)', 'Population (in thousands) total'], dtype='object')`
  - `df.dtypes` -> `Country` (`object`), `CountryID` (`int64`), `Continent` (`int64`), remaining 6 numeric columns (`float64`).
  - Series slicing: `country_series[-5:]` -> indices 197–201 (`Vietnam`, `West Bank and Gaza`, `Yemen`, `Zambia`, `Zimbabwe`).

### Slides 61–64: Describing pandas DataFrames
Statistical methods table:
- `describe` (slide wrote `describes`): small table with descriptive statistics (`count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`).
- `count`: number of non-NaN items.
- `mad`: mean absolute deviation (robust measure similar to standard deviation; note: removed in pandas 2.0).
- `median`: median (50th percentile).
- `min`: minimum value.
- `max`: maximum value.
- `mode`: most frequently occurring value.
- `std`: standard deviation (square root of variance).
- `var`: variance.
- `skew`: skewness (distribution symmetry).
- `kurt`: kurtosis (distribution shape).

Examples on `WHO_first9cols.csv`:
- `df.describe()` returns summary stats across the 8 numeric columns (e.g., `CountryID` count 202, mean 101.5; `Adult literacy rate (%)` count 131, mean 78.871756, median 86.5, std 20.415760).
- `df.count()` shows non-null counts per column (e.g. `Country`: 202, `Adult literacy rate (%)`: 131, `Population (in thousands) total`: 189).
- `df.median()` and `df.std()` return per-column median and standard deviation.

---

## Section 9: Grouping and Joining DataFrames (Slide 65)

### Slide 65: Grouping and Joining
- Grouping is a data aggregation operation inspired by relational databases (`GROUP BY` keyword).
- Aggregate functions on groups: `mean`, `min`, `max`, `count`, `sum`.
- Based on the **split-apply-combine** strategy:
  1. Divide data into groups.
  2. Apply an aggregate operation (`mean`, `min`, `max`, `count`, `sum`) on each group.
  3. Combine results from each group.
- *(Note: The attached slides introduce grouping concepts on Slide 65 but do not include code examples for `groupby`, `merge`, `join`, or `concat`, nor do they cover Quandl data.)*

---

## Section 10: Working with Missing Values (Slides 66–68)

### Slides 66–68: Detecting, Dropping, and Filling Missing Values
- Real-world datasets are messy/noisy with missing or faulty values.
- **Check missing values:** `pd.isnull(df).sum()` returns count of `True` (null) values per column (on `WHO_first9cols.csv`: `Country` 0, `CountryID` 0, `Continent` 0, `Adolescent fertility rate (%)` 25, `Adult literacy rate (%)` 71, `Gross national income per capita (PPP international $)` 24, `Net primary school enrolment ratio female (%)` 23, `Net primary school enrolment ratio male (%)` 23, `Population (in thousands) total` 13).
- **Drop missing values:** `df.dropna(inplace=True)` deletes rows with missing values in-place; `df.info()` drops from 202 entries to 118 non-null entries (`9.2+ KB`).
- **Fill missing values:** `df.fillna(0, inplace=True)` fills missing values with 0 (or mean/median/constant); `df.info()` retains all 202 non-null entries (`14.3+ KB`).

---

## Section 11: Creating Pivot Tables (Slides 69–70)

### Slides 69–70: `pd.pivot_table()`
- A pivot table is a summary table (popularized in Excel) used to summarize DataFrames using an aggregate function (`mean`, `min`, `max`, `sum`).
- Dataset `purchase.csv` columns: `Weather`, `Food`, `Price`, `Number` (e.g., `cold/soup/3.745401/8`, `hot/soup/9.50714/8`, `cold/icecream/7.319939/8`, `hot/chocolate/5.986585/8`).
- Code:
  ```python
  pd.pivot_table(purchase, values='Number', index=['Weather',], columns=['Food'], aggfunc=np.sum)
  ```
- Output:
  - `cold`: `chocolate` = `NaN`, `icecream` = `16.0`, `soup` = `16.0`
  - `hot`: `chocolate` = `8.0`, `icecream` = `8.0`, `soup` = `8.0`

---

## Section 12: Dealing with Dates (Slides 71–73)

### Slides 71–73: Date Ranges, `to_datetime()`, and Error Handling
- Motivation: dates are messy (Y2K bug, 2038 problem, time zones); essential for time-series datasets.
- `pd.date_range('01-01-2000', periods=45, freq='D')` creates a `DatetimeIndex` of 45 daily dates from `2000-01-01` to `2000-02-14` with `dtype='datetime64[ns]'` (note: slide text says "January 1, 2020" while code uses `'01-01-2000'`).
- `pd.to_datetime('1/1/1970')` -> `Timestamp('1970-01-01 00:00:00')`.
- Custom format: `pd.to_datetime(['20200101', '20200102'], format='%Y%m%d')` -> `DatetimeIndex(['2020-01-01', '2020-01-02'], dtype='datetime64[ns]', freq=None)`.
- Handling invalid strings:
  - `pd.to_datetime(['20200101', 'not a date'])` raises `ValueError: ('Unknown string format:', 'not a date')`.
  - `pd.to_datetime(['20200101', 'not a date'], errors='coerce')` sets invalid entries to `NaT`: `DatetimeIndex(['2020-01-01', 'NaT'], dtype='datetime64[ns]', freq=None)`.

---

## Section 13: Linear Algebra — Polynomials, Determinant, Rank, Inverse, Linear Systems (Slides 74–86)

### Slide 74: Linear Algebra Overview
- Core foundation for data professionals working with vectors and matrices; underlies machine learning and deep learning algorithms.

### Slides 75–77: Fitting to Polynomials with NumPy
- Polynomial functions: linear, quadratic, cubic, quartic.
- `np.polyfit(x, y, deg)`: least-squares polynomial fit returning coefficients.
- `np.polyval(coefs, x)`: evaluates polynomial at given points.
- `np.linspace(start, stop, num)`: generates equally separated values in a closed interval.
- Example:
  ```python
  import numpy as np
  import matplotlib.pyplot as plt
  v1 = np.random.rand(10)
  v2 = np.random.rand(10)
  sequence = np.linspace(v1.min(), v1.max(), num=len(v1)*10)
  coefs = np.polyfit(v1, v2, 3)  # cubic (degree 3; slide comment mistakenly says "4 degrees")
  polynomial_sequence = np.polyval(coefs, sequence)
  plt.plot(sequence, polynomial_sequence)
  plt.show()
  ```

### Slides 78–79: Determinant
- Scalar value calculated only for square matrices; helps compute matrix inverses and solve linear equations.
- `np.linalg.det(mat)`:
  ```python
  mat = np.mat([[2,4],[5,7]])
  np.linalg.det(mat)  # -5.999999999999998 (exact: 2*7 - 4*5 = -6)
  ```

### Slides 80–81: Finding the Rank of a Matrix
- Rank represents the amount of independent information in a matrix (number of linearly independent rows or columns).
- `from numpy.linalg import matrix_rank`:
  ```python
  mat = np.array([[5, 3, 1], [5, 3, 1], [1, 0, 5]])
  matrix_rank(mat)  # 2 (first two rows are identical)
  ```

### Slides 82–83: Matrix Inverse using NumPy
- For a square matrix $A$ and its inverse $A^{-1}$: $A A^{-1} = I$.
- `np.linalg.inv(mat)`:
  ```python
  mat = np.mat([[2,4],[5,7]])
  inverse = np.linalg.inv(mat)
  # [[-1.16666667  0.66666667]
  #  [ 0.83333333 -0.33333333]]
  ```

### Slides 84–86: Solving Linear Equations using NumPy
- Solve $Ax = B$ using `np.linalg.solve(A, B)` and verify with `np.dot(A, solution)`.
- Example:
  $$x_1 + x_2 = 200$$
  $$3x_1 + 2x_2 = 450$$
  ```python
  A = np.mat([[1,1],[3,2]])
  B = np.array([200, 450])
  solution = np.linalg.solve(A, B)  # [50. 150.]
  np.dot(A, solution)               # [[200. 450.]]
  ```

---

## Section 14: SVD and Eigenvalues / Eigenvectors (Slides 87–91)

### Slides 87–88: Decomposing a Matrix using SVD
- Matrix decomposition (factorization) methods: LU, QR ($Q$ orthogonal, $R$ upper-triangular), Cholesky, and SVD.
- SVD decomposes a matrix into singular vectors and singular values: $A = U \Sigma V^T$.
- Widely used in signal processing, computer vision, NLP (topic modeling), and recommender systems.
- Example (`mat = np.array([[5, 3, 1],[5, 3, 0],[1, 0, 5]])`):
  - Uses `from scipy.linalg import svd` (text also notes `numpy.linalg.svd`):
  - `U, Sigma, V_transpose = svd(mat)`
  - Singular values (`Sigma`): `[8.42757145, 4.89599358, 0.07270729]`

### Slides 89–91: Eigenvectors and Eigenvalues using NumPy
- Solutions to $Ax = \lambda x$, where $A$ is a square matrix, $x$ is the eigenvector, and $\lambda$ is the eigenvalue.
- Used in SVD, spectral clustering, and PCA.
- `np.linalg.eig(mat)` returns `(eigenvalues, eigenvectors)`; `np.linalg.eigvals(mat)` returns only eigenvalues.
- Example on `mat = np.mat([[2,4],[5,7]])`:
  - Eigenvalues: `[-0.62347538, 9.62347538]`
  - Eigenvectors: `[[-0.83619408, -0.46462222], [0.54843365, -0.885509]]`

---

## Section 15: Generating Random Numbers (Slide 92)

### Slide 92: Generating Random Numbers
- Applications: Monte Carlo simulation, cryptography, initializing passwords, stochastic processes.
- Pseudo-random numbers are used in practice for discrete and continuous data.
- Example:
  ```python
  import numpy as np
  random_mat = np.random.random((3,3))
  print("Random Matrix: \n", random_mat)
  # [[0.90613234 0.83146869 0.90874706]
  #  [0.59459996 0.46961249 0.61380679]
  #  [0.89453322 0.93890312 0.56903598]]
  ```
