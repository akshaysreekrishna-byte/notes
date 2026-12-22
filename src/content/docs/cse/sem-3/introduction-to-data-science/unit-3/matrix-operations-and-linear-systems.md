---
title: "Determinant, Rank, Inverse, and Linear Systems"
description: "How to compute determinants, matrix rank, inverses, pseudoinverses, and linear system solutions in NumPy."
---

Many data science tasks—from fitting linear models to transforming coordinate spaces—reduce to systems of linear equations written in matrix form as $Ax = b$. Before solving such a system or inverting the coefficient matrix $A$, you need to know whether a unique solution exists and how sensitive the calculation is to rounding errors. NumPy's `np.linalg` module provides standard routines to test invertibility, measure independent information in a matrix, compute exact or generalized inverses, and solve linear systems reliably.

## Determinant

For a square $n \times n$ matrix $A$, the **determinant** $\det(A)$ is a single scalar that measures the signed scaling factor of the linear transformation represented by $A$. Geometrically, in two dimensions $|\det(A)|$ is the area of the parallelogram spanned by the columns of $A$, and in three dimensions it is the volume of the parallelepiped they span; a negative sign indicates that the transformation reverses orientation.

:::note[Definition]
A square matrix $A$ is **invertible** (or **non-singular**) if $\det(A) \neq 0$, meaning its transformation preserves dimension and can be undone. It is **singular** if $\det(A) = 0$, meaning the transformation collapses space onto a lower-dimensional line or plane and has no inverse.
:::

In NumPy, `np.linalg.det(A)` computes the determinant using LU factorization. Consider a $2 \times 2$ invertible matrix $A$ where $\det(A) = (4)(3) - (2)(1) = 10$, alongside a singular matrix $S$ whose second row is half of its first row.

```python
import numpy as np

A = np.array([[4, 2], [1, 3]], dtype=float)
S = np.array([[2, 4], [1, 2]], dtype=float)

print(np.linalg.det(A))  # 10.000000000000002
print(np.linalg.det(S))  # 0.0
```

Notice that `np.linalg.det(A)` returns `10.000000000000002` rather than `10.0` because IEEE 754 floating-point arithmetic introduces tiny rounding errors during factorization. For the same reason, an almost-singular matrix can yield a determinant like `1e-16` instead of exact zero, so you should never test invertibility with `np.linalg.det(A) == 0`.

## Rank of a matrix

Unlike the determinant, which is defined only for square matrices, the **rank** applies to any $m \times n$ matrix $A$. The rank is the maximum number of linearly independent rows (which always equals the maximum number of linearly independent columns) and represents the true dimension of the space spanned by the columns of $A$.

- **Full-rank matrix:** A matrix whose rank equals $\min(m, n)$, meaning every row (when $m \le n$) or every column (when $n \le m$) contributes independent information without redundancy.
- **Rank-deficient matrix:** A matrix whose rank is strictly less than $\min(m, n)$, indicating that at least one row or column can be written as a linear combination of the others.

NumPy computes rank via `np.linalg.matrix_rank(A)`, which counts singular values above a small numerical tolerance; for the decomposition behind singular values, see [SVD, Eigenvalues, and Eigenvectors](../svd-and-eigenvalues/). Because `matrix_rank` inspects singular values rather than multiplying pivots, it detects near-dependence far more reliably than checking whether $\det(A)$ is close to zero.

```python
R = np.array([[1, 0], [0, 1], [1, 1]], dtype=float)

print(np.linalg.matrix_rank(A))  # 2 (full rank: min(2, 2) = 2)
print(np.linalg.matrix_rank(S))  # 1 (rank-deficient: row 1 = 2 * row 2)
print(np.linalg.matrix_rank(R))  # 2 (full column rank: min(3, 2) = 2)
```

## Matrix inverse and pseudoinverse

For a square invertible matrix $A$, the **matrix inverse** $A^{-1}$ satisfies $A A^{-1} = A^{-1} A = I$, where $I$ is the $n \times n$ identity matrix. In NumPy, `np.linalg.inv(A)` computes $A^{-1}$ for square full-rank matrices and raises `LinAlgError` if $A$ is singular or non-square.

When $A$ is singular or rectangular ($m \neq n$), no exact inverse exists, so you use `np.linalg.pinv(A)` to compute the **Moore-Penrose pseudoinverse** $A^+$. Computed using singular value decomposition, $A^+$ yields the minimum-norm least-squares mapping even when columns are dependent or rows outnumber columns.

```python
A_inv = np.linalg.inv(A)
print(A_inv)
# [[ 0.3 -0.2]
#  [-0.1  0.4]]

print(A @ A_inv)
# [[ 1.00000000e+00  0.00000000e+00]
#  [-2.77555756e-17  1.00000000e+00]]

print(np.allclose(A @ A_inv, np.eye(2)))  # True

S_pinv = np.linalg.pinv(S)
print(S_pinv)
# [[0.08 0.04]
#  [0.16 0.08]]
```

To verify $A A^{-1} = I$ in code, multiply with the `@` operator and check with `np.allclose(A @ A_inv, np.eye(n))`. As the product above shows, off-diagonal entries such as `-2.77555756e-17` are zero up to floating-point precision, so `==` returns `False`.

## Solving linear systems

Suppose you want to solve the square linear system $Ax = b$, such as $4x_1 + 2x_2 = 10$ and $x_1 + 3x_2 = 5$, whose exact solution is $x = [2, 1]^T$. Although mathematically $x = A^{-1}b$, in numerical computing you should call `np.linalg.solve(A, b)` instead of computing `np.linalg.inv(A) @ b`.

| Method | Algorithm | Speed and memory | Numerical stability |
|---|---|---|---|
| `np.linalg.solve(A, b)` | Direct LU factorization with partial pivoting | Faster; solves for $b$ directly without forming $A^{-1}$ | Higher accuracy; lower rounding-error amplification |
| `np.linalg.inv(A) @ b` | Full matrix inversion followed by matrix-vector multiply | Roughly three times more floating-point work | Lower accuracy; especially fragile on ill-conditioned matrices |

When a system is **overdetermined** ($m > n$, meaning more equations than unknowns), an exact solution usually does not exist because no single $x$ satisfies every row simultaneously. Calling `np.linalg.lstsq(A, b, rcond=None)` finds the least-squares vector $x$ that minimizes the squared residual norm $\|Ax - b\|_2^2$.

```python
b = np.array([10.0, 5.0])
x = np.linalg.solve(A, b)
print(x)  # [2. 1.]

b_over = np.array([1.0, 2.0, 4.0])
x_ls, residuals, rank, s = np.linalg.lstsq(R, b_over, rcond=None)
print(np.round(x_ls, 4))       # [1.3333 2.3333]
print(np.round(residuals, 4))  # [0.3333]
```

Here, `R` and `b_over` encode $x_1 = 1$, $x_2 = 2$, and $x_1 + x_2 = 4$, which cannot all hold at once. `np.linalg.lstsq` compromises at $x = [4/3, 7/3]^T$ with summed squared residual $1/3$.

:::caution[Common mistake]
Do not solve $Ax = b$ using `np.linalg.inv(A) @ b`, and do not pass non-square or singular matrices to `np.linalg.solve` or `np.linalg.inv`. Use `np.linalg.solve` for square invertible systems, `np.linalg.lstsq` for overdetermined or rank-deficient systems, and `np.allclose` rather than `==` when verifying matrix identities.
:::
