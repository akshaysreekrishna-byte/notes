---
title: "SVD, Eigenvalues, and Eigenvectors"
description: "How eigenvalues, eigenvectors, and Singular Value Decomposition factor matrices and reduce dimensions in NumPy."
---

Data matrices represent linear transformations that stretch, rotate, and project vectors across feature spaces. Factoring a matrix into invariant directions and scaling factors exposes its dominant patterns, enables dimensionality reduction, and supports data compression. For determinants, rank, inverses, and solving linear systems directly, see [Determinant, Rank, Inverse, and Linear Systems](../matrix-operations-and-linear-systems/).

:::note[Definition]
For a square matrix $A$, a nonzero vector $v$ is an **eigenvector** with scalar **eigenvalue** $\lambda$ if $Av = \lambda v$. For any $m \times n$ matrix $A$, its **Singular Value Decomposition (SVD)** is the factorization $A = U \Sigma V^T$, where $U$ and $V$ have orthonormal columns and $\Sigma$ holds non-negative singular values in descending order.
:::

## Eigenvalues and eigenvectors

Multiplying a vector by a square matrix $A$ usually rotates it onto a new line, but eigenvectors keep their original direction and only scale by $\lambda$. Rearranging $Av = \lambda v$ gives $(A - \lambda I)v = 0$, which has nonzero solutions only when $A - \lambda I$ is singular. NumPy computes these pairs with `np.linalg.eig` for general square matrices and `np.linalg.eigh` for symmetric ($A = A^T$) or Hermitian ($A = A^H$) matrices.

| Function | Required matrix | Eigenvalue type and order | Eigenvector property |
|---|---|---|---|
| `np.linalg.eig` | Any square $n \times n$ | Real or complex, unsorted | Unit length, not guaranteed orthogonal |
| `np.linalg.eigh` | Symmetric or Hermitian | Guaranteed real, ascending order | Guaranteed orthonormal ($Q^T Q = I$) |

Notice that `np.linalg.eig` can return complex `dtype` outputs (with `+0.j`) even when eigenvalues are mathematically real, whereas `np.linalg.eigh` uses symmetric structure to return real arrays and run faster.

### Worked example: computing and verifying `eig` and `eigh`

Both functions return a 1D array of eigenvalues and a 2D array whose **columns** are the corresponding unit-length eigenvectors.

```python
import numpy as np

M = np.array([[4.0, 1.0], [2.0, 3.0]])
vals, vecs = np.linalg.eig(M)
print("eig values:", vals)
# eig values: [5.+0.j 2.+0.j]

# Verify Av = lambda * v for the first eigenpair (column 0)
v0 = vecs[:, 0]
print("M @ v0:", np.round(M @ v0, 4))        # [3.5355+0.j 3.5355+0.j]
print("l0 * v0:", np.round(vals[0] * v0, 4)) # [3.5355+0.j 3.5355+0.j]
print("Match:", np.allclose(M @ v0, vals[0] * v0))  # True

S = np.array([[2.0, 1.0], [1.0, 2.0]])
evals, evecs = np.linalg.eigh(S)
print("eigh values:", evals)                 # [1. 3.]
print("Q^T @ Q:\n", np.round(evecs.T @ evecs, 4))
# [[1. 0.]
#  [0. 1.]]
```

Here `M @ v0` matches `vals[0] * v0` to machine precision, confirming $Mv = \lambda v$. For the symmetric matrix $S$, `eigh` sorts the eigenvalues as `[1., 3.]` and produces orthonormal eigenvectors satisfying $Q^T Q = I$.

## Singular Value Decomposition

Eigendecomposition applies only to square matrices, and non-symmetric matrices can yield complex eigenvalues or fail to have a full basis of eigenvectors. SVD overcomes both limits by factoring any $m \times n$ matrix $A$ into three matrices:

$$
A = U \Sigma V^T
$$

Each factor has a distinct geometric role when $A$ transforms an input vector from $\mathbb{R}^n$ to $\mathbb{R}^m$:

- **$U$ (left singular vectors):** an $m \times m$ orthogonal matrix whose columns form an orthonormal basis for the output space $\mathbb{R}^m$.
- **$\Sigma$ (singular values):** an $m \times n$ diagonal matrix holding non-negative singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_{\min(m,n)} \ge 0$ sorted from largest to smallest.
- **$V^T$ (right singular vectors transposed):** an $n \times n$ orthogonal matrix whose rows are the transposed orthonormal input basis vectors in $\mathbb{R}^n$.

In NumPy, `np.linalg.svd(A)` returns `(U, s, Vt)`, where `s` is a 1D array of singular values rather than a 2D matrix, and `Vt` is already transposed ($V^T$). Setting `full_matrices=True` (the default) returns full square matrices of shapes `(m, m)` and `(n, n)`. Setting `full_matrices=False` computes the economy SVD of shapes `(m, k)` for `U` and `(k, n)` for `Vt`, where $k = \min(m, n)$, avoiding extra columns or rows that multiply by zero in $\Sigma$.

## Matrix reconstruction and low-rank approximation

With `full_matrices=False`, `U` has shape `(m, k)`, `s` has length `k`, and `Vt` has shape `(k, n)`, so forming `np.diag(s)` lets `U @ np.diag(s) @ Vt` reconstruct $A$ exactly. Writing the product as a sum of rank-1 outer products exposes how each singular value contributes to $A$:

$$
A = \sum_{i=1}^{k} \sigma_i u_i v_i^T
$$

Keeping only the first $r < k$ terms produces the closest rank-$r$ approximation $A_r$ to $A$, because singular values are ordered by magnitude and the dropped terms carry the smallest energy.

```python
A = np.array([[3.0, 2.0], [2.0, 3.0], [0.0, 0.0]])

U_full, s, Vt_full = np.linalg.svd(A, full_matrices=True)
print("Full shapes:", U_full.shape, s.shape, Vt_full.shape)
# Full shapes: (3, 3) (2,) (2, 2)

U, s, Vt = np.linalg.svd(A, full_matrices=False)
print("Reduced shapes:", U.shape, s.shape, Vt.shape)
# Reduced shapes: (3, 2) (2,) (2, 2)
print("Singular values:", s)                 # [5. 1.]

A_reconstructed = U @ np.diag(s) @ Vt
print("Exact match:", np.allclose(A, A_reconstructed))  # True

A_rank1 = s[0] * np.outer(U[:, 0], Vt[0, :])
print("Rank-1 approximation:\n", A_rank1)
# [[ 2.5  2.5]
#  [ 2.5  2.5]
#  [-0.  -0. ]]
```

Notice how `full_matrices=False` shrinks `U` from `(3, 3)` to `(3, 2)` while preserving every nonzero singular value `[5., 1.]`. Dropping $\sigma_2 = 1$ leaves the rank-1 matrix with entries `2.5`, capturing the dominant pattern of $A$.

:::caution[Common mistake]
Students frequently index `vecs[0]` instead of `vecs[:, 0]` when extracting eigenvectors from `eig` or `eigh`, taking a row instead of a column. With `np.linalg.svd`, common errors are passing the 1D vector `s` directly into `U @ s @ Vt` without `np.diag(s)` and transposing `Vt` again (`Vt.T`), since NumPy already returns $V^T$.
:::
