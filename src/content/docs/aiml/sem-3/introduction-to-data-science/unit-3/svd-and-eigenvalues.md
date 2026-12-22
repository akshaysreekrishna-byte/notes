---
title: "SVD, Eigenvalues, and Eigenvectors"
description: "How Singular Value Decomposition factors matrices and how NumPy computes eigenvalues and eigenvectors for data science."
---

Raw data matrices often hide patterns, noise, and redundant features. Matrix decomposition factors a matrix into simpler pieces so algorithms can compress data, remove noise, or isolate dominant directions. Two closely related decompositions perform this work: **Singular Value Decomposition (SVD)** for any matrix shape, and **eigendecomposition** for invariant directions of square matrices.

## Matrix decomposition methods and SVD

Linear algebra offers four standard factorizations, chosen according to matrix shape and symmetry.

| Method | Matrix requirement | Factors produced | Typical use |
|---|---|---|---|
| LU | Square matrix | Lower triangular $L$, upper triangular $U$ | Solving repeated linear systems |
| QR | Any $m \times n$ matrix | Orthogonal $Q$, upper triangular $R$ | Least-squares fitting and eigenvalue solvers |
| Cholesky | Symmetric positive-definite matrix | Lower triangular $L$ with $A = L L^T$ | Fast optimization and simulation |
| SVD | Any $m \times n$ matrix | Orthogonal $U, V^T$ and diagonal $\Sigma$ | Compression, denoising, and recommender systems |

Unlike LU or Cholesky, SVD succeeds on rectangular, rank-deficient, and non-symmetric matrices.

:::note[Definition]
The **Singular Value Decomposition** of an $m \times n$ matrix $A$ is $A = U \Sigma V^T$, where $U$ is an $m \times m$ orthogonal matrix of **left singular vectors**, $\Sigma$ is an $m \times n$ diagonal matrix of non-negative **singular values** ($\sigma_1 \ge \sigma_2 \ge \dots \ge 0$), and $V^T$ is the transpose of an $n \times n$ orthogonal matrix $V$ of **right singular vectors**.
:::

Multiplying a vector by $A$ happens in three steps: $V^T$ rotates the input into an orthogonal basis, $\Sigma$ scales each axis by its singular value $\sigma_i$, and $U$ rotates the result into the output space. Because singular values are ordered from largest to smallest, leading terms hold the main structure while tiny singular values represent noise.

### Decomposing a matrix in Python

Both `scipy.linalg.svd` and `np.linalg.svd` factor a two-dimensional array created with [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/). Both return `Sigma` as a 1D vector of singular values rather than a 2D diagonal matrix, and return the transposed matrix `V_transpose` ($V^T$) directly.

```python
import numpy as np
# Equivalent to: from scipy.linalg import svd
mat = np.array([[5, 3, 1],
                [5, 3, 0],
                [1, 0, 5]])

U, Sigma, V_transpose = np.linalg.svd(mat)
print("Singular values:", Sigma)
# Output: [8.42757145 4.89599358 0.07270729]

# Reconstruct the original 3x3 matrix
reconstructed = U @ np.diag(Sigma) @ V_transpose
print("Matches original:", np.allclose(reconstructed, mat))
# Output: True
```

Here, the first two singular values (`8.43` and `4.90`) dwarf the third (`0.073`), showing that `mat` lies nearly in a two-dimensional subspace. Truncating small singular values powers low-rank approximations in signal processing, image compression in computer vision, Latent Semantic Analysis (topic modeling) in natural language processing, and collaborative filtering for recommender systems.

## Eigenvectors and eigenvalues

Whereas SVD works on any matrix, **eigenvalues** and **eigenvectors** describe how a square $n \times n$ matrix $A$ scales vectors along invariant directions.

:::note[Definition]
For a square matrix $A$, a non-zero vector $x$ is an **eigenvector** with **eigenvalue** $\lambda$ when multiplying $x$ by $A$ scales $x$ without changing its line of direction: $Ax = \lambda x$.
:::

Rewriting $Ax = \lambda x$ as $(A - \lambda I)x = 0$ shows that a non-zero solution $x$ exists only when $A - \lambda I$ is singular, meaning $\det(A - \lambda I) = 0$; see [Determinant, Rank, Inverse, and Linear Systems](../matrix-operations-and-linear-systems/) for determinants and singular matrices. Solving $\det(A - \lambda I) = 0$ yields the eigenvalues, and substituting each $\lambda$ back gives its eigenvector.

### Worked example with NumPy

Consider $A = \begin{bmatrix} 2 & 4 \\ 5 & 7 \end{bmatrix}$. Older lecture notes construct it with `np.mat([[2, 4], [5, 7]])`, which was deprecated and removed in NumPy 2.0, so modern code uses `np.array` instead.

**Step 1.** Form the characteristic equation $\det(A - \lambda I) = 0$:

$$(2 - \lambda)(7 - \lambda) - (4)(5) = \lambda^2 - 9\lambda - 6 = 0$$

**Step 2.** Apply the quadratic formula:

$$\lambda = \frac{9 \pm \sqrt{81 + 24}}{2} = \frac{9 \pm \sqrt{105}}{2}$$

This yields $\lambda_1 \approx -0.62347538$ and $\lambda_2 \approx 9.62347538$.

**Step 3.** Compute eigenvalues and unit-length eigenvectors in NumPy. `np.linalg.eig(mat)` returns `(eigenvalues, eigenvectors)`, whereas `np.linalg.eigvals(mat)` returns only the eigenvalues.

```python
import numpy as np

mat = np.array([[2, 4],
                [5, 7]])

eigenvalues, eigenvectors = np.linalg.eig(mat)
print("Eigenvalues:", eigenvalues)
print("Eigenvectors:\n", eigenvectors)
# Eigenvalues:  [-0.62347538+0.j  9.62347538+0.j]
# Eigenvectors: [[-0.83619408+0.j -0.46462222+0.j]
#                [ 0.54843365+0.j -0.885509  +0.j]]

only_vals = np.linalg.eigvals(mat)
```

Because non-symmetric matrices can have complex eigenvalues, NumPy 2.x may return `complex128` arrays with `+0.j` even when the roots are real. Column `eigenvectors[:, 0]` corresponds to $\lambda_1 \approx -0.6235$, and column `eigenvectors[:, 1]` corresponds to $\lambda_2 \approx 9.6235$.

## Applications in data science

Eigendecomposition underpins core dimensionality-reduction and clustering algorithms because it isolates orthogonal axes of variance or graph connectivity.

- **Computing SVD:** For any real matrix $A$, the symmetric matrices $A^T A$ and $A A^T$ have eigenvalues equal to $\sigma_i^2$, while their eigenvectors form the columns of $V$ and $U$.
- **Principal Component Analysis (PCA):** PCA computes eigenvectors and eigenvalues of the covariance matrix and projects data onto the eigenvectors with the largest eigenvalues to maximize retained variance.
- **Spectral clustering:** Spectral clustering builds a similarity graph Laplacian matrix and uses its smallest eigenvectors to embed points so non-convex clusters separate cleanly.

:::caution[Common mistake]
Reading rows instead of columns from `eigenvectors` returned by `np.linalg.eig(mat)`. In NumPy, the eigenvector matching `eigenvalues[i]` is column `eigenvectors[:, i]`, not row `eigenvectors[i, :]`. Also remember that `np.linalg.svd` returns a 1D `Sigma` array and already returns $V^T$ rather than $V$.
:::
