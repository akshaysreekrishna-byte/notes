---
title: "Determinant, Rank, Inverse, and Linear Systems"
description: "How to compute matrix determinants, rank, inverses, and exact linear system solutions in NumPy."
---

Many data science tasks—checking whether dataset features carry redundant information, reversing a linear transformation, or solving simultaneous equations—depend on four core operations built on 2D [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/). Together, the determinant, matrix rank, and matrix inverse tell you whether a linear system has a unique solution, while `np.linalg.solve` computes that solution directly. Matrix factorizations and eigen-analysis for rectangular or large systems are covered separately in [SVD, Eigenvalues, and Eigenvectors](../svd-and-eigenvalues/).

## Determinant of a square matrix

The **determinant** is a single scalar value defined exclusively for an $n \times n$ square matrix. Geometrically, it measures the factor by which the matrix scales area or volume; algebraically, it acts as a gatekeeper for invertibility and unique solutions. A square matrix $A$ has an inverse—and the system $Ax = B$ has a unique solution—if and only if $\det(A) \neq 0$. When $\det(A) = 0$, the matrix is called **singular**, meaning at least one row can be written as a combination of the others.

In NumPy, `np.linalg.det` computes the determinant using floating-point LU factorization rather than exact integer arithmetic, which can leave tiny rounding errors in the final digit. Passing a non-square array raises a `LinAlgError`.

```python
import numpy as np

mat = np.array([[2, 4], [5, 7]])
det_val = np.linalg.det(mat)
print(det_val)  # -5.999999999999998 (exact: 2*7 - 4*5 = -6)
```

For this $2 \times 2$ matrix, the exact value is $2(7) - 4(5) = -6$, and the nonzero result confirms that `mat` is invertible.

## Finding the rank of a matrix

While the determinant applies only to square matrices, **rank** applies to any $m \times n$ matrix and captures how much independent information it contains. If a dataset has duplicate columns or columns that are exact multiples of others, the extra columns add no new information and reduce the rank.

:::note[Definition]
The **rank** of a matrix is the maximum number of linearly independent rows (which always equals the maximum number of linearly independent columns). For an $m \times n$ matrix, the rank cannot exceed $\min(m, n)$.
:::

A matrix whose rank equals $\min(m, n)$ is **full rank**; a matrix with a smaller rank is **rank-deficient**. In NumPy, `np.linalg.matrix_rank` determines the rank by counting singular values that exceed a numerical tolerance.

```python
from numpy.linalg import matrix_rank

deficient = np.array([[5, 3, 1], [5, 3, 1], [1, 0, 5]])
full = np.array([[5, 3, 1], [5, 3, 0], [1, 0, 5]])

print(matrix_rank(deficient))  # 2 (first two rows are identical)
print(matrix_rank(full))       # 3 (all three rows are independent)
```

Because `deficient` repeats its first row, only two rows are independent, so its rank drops from 3 to 2 and its determinant becomes zero.

## Matrix inverse using NumPy

For a square, non-singular matrix $A$, its **inverse** $A^{-1}$ is the unique matrix that undoes the transformation of $A$, satisfying $A A^{-1} = A^{-1} A = I$, where $I$ is the identity matrix. Computing $A^{-1}$ requires $A$ to be square and full rank; if $\det(A) = 0$, `np.linalg.inv` raises a `LinAlgError`.

```python
mat = np.array([[2, 4], [5, 7]])
inverse = np.linalg.inv(mat)
print(inverse)
# [[-1.16666667  0.66666667]
#  [ 0.83333333 -0.33333333]]
```

Older lecture notes often build matrices with `np.mat(...)`, which creates a deprecated `np.matrix` object and was removed in NumPy 2.0 (`AttributeError`). Always use standard 2D `np.array` objects instead, and note how multiplication syntax differs between the two types.

| Feature | Modern `np.array` | Legacy `np.mat` (deprecated/removed) |
|---|---|---|
| Status in NumPy 2.x | Standard array type | `np.mat` removed in NumPy 2.0 |
| `*` operator | Elementwise multiplication | Matrix multiplication |
| `@` or `np.dot` | Matrix multiplication | Matrix multiplication |

## Solving linear systems with NumPy

A system of $n$ linear equations in $n$ unknowns is written in matrix form as $Ax = B$, where $A$ is the $n \times n$ coefficient matrix, $x$ is the column vector of unknowns, and $B$ is the right-hand side vector. Although you could theoretically compute $x = A^{-1}B$, `np.linalg.solve(A, B)` is both faster and numerically more accurate because it solves the system directly via LU factorization without forming $A^{-1}$.

### Worked example: solving a two-equation system

Consider the linear system with two unknowns $x_1$ and $x_2$:

$$x_1 + x_2 = 200$$

$$3x_1 + 2x_2 = 450$$

**Step 1.** Represent the coefficients as a 2D array `A` and the right-hand side as a 1D array `B`. Here $\det(A) = (1)(2) - (1)(3) = -1 \neq 0$, so a unique solution exists.

**Step 2.** Call `np.linalg.solve(A, B)` to obtain the solution vector $x$, and verify that $Ax$ recovers $B$ using `np.dot(A, solution)`.

```python
A = np.array([[1, 1], [3, 2]])
B = np.array([200, 450])

solution = np.linalg.solve(A, B)
print(solution)             # [ 50. 150.]
print(np.dot(A, solution))  # [200. 450.]
```

The solution is $x_1 = 50$ and $x_2 = 150$. Because `A` is a modern 2D `np.array` and `solution` is 1D, `np.dot(A, solution)` returns a 1D array `[200. 450.]` matching `B` (whereas legacy `np.mat` returned a 2D `[[200. 450.]]`).

:::caution[Common mistake]
Students often lose marks by calling `np.linalg.inv(A)` on a singular or non-square matrix—which raises `LinAlgError`—or by using `np.mat` from older slides, which fails in NumPy 2.0 and changes `*` from elementwise to matrix multiplication. On `np.array`, always use `@` or `np.dot` for matrix multiplication, and check that floating-point outputs like `-5.999999999999998` are understood as $-6$ up to rounding error.
:::
