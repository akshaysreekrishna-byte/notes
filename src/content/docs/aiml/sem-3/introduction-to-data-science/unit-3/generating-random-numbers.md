---
title: "Generating Random Numbers with NumPy"
description: "How pseudo-random numbers work in NumPy, their applications, and how to generate random arrays."
---

Computers generate **pseudo-random numbers** using deterministic algorithms that start from an initial value called a **seed** and produce sequences that appear statistically random. In practice, these generators supply both **discrete** values (such as integer counts or sampled indices) and **continuous** values (such as real numbers drawn from $[0, 1)$). Random number generation underpins Monte Carlo simulations, stochastic process modeling, cryptography, and password initialization, though security-critical tasks like cryptography and password generation require cryptographically secure generators rather than predictable pseudo-random sequences.

:::note[Definition]
A **pseudo-random number generator (PRNG)** computes a reproducible, deterministic sequence of numbers whose statistical properties approximate true randomness.
:::

## Generating random arrays in NumPy

NumPy builds random [NumPy Arrays and Data Types](../numpy-arrays-and-dtypes/) directly from continuous or discrete distributions, while matrix operations on those arrays are covered in [Determinant, Rank, Inverse, and Linear Systems](../matrix-operations-and-linear-systems/). The lecture notes use the legacy global function `np.random.random((3, 3))` to fill a $3 \times 3$ matrix with uniform floats in $[0, 1)$. Modern NumPy recommends creating an explicit generator object with `np.random.default_rng(seed)`, which isolates random state and guarantees reproducible runs.

```python
import numpy as np

# Legacy global API shown in lecture notes
legacy_mat = np.random.random((3, 3))

# Modern NumPy generator API (seeded for reproducibility)
rng = np.random.default_rng(42)
random_mat = rng.random((3, 3))
print(random_mat)
# [[0.77395605 0.43887844 0.85859792]
#  [0.69736803 0.09417735 0.97562235]
#  [0.7611397  0.78606431 0.12811363]]
```
