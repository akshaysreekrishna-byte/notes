---
title: "Generating Random Numbers with NumPy"
description: "How NumPy generates pseudo-random numbers for discrete and continuous data, and when to use modern default_rng()."
---

Computers generate **pseudo-random numbers** deterministically from mathematical algorithms and an initial seed, producing sequences that mimic true randomness for both discrete and continuous data. While standard pseudo-random generators suffice for numerical experiments, security-sensitive tasks require specialized cryptographic generators.

:::note[Definition]
A **pseudo-random number generator (PRNG)** computes a sequence of numbers determined by an initial state (seed) whose statistical properties approximate independent random draws.
:::

## Applications and data types

Random number generation underpins **Monte Carlo simulation** for approximating complex integrals, **stochastic processes** that model systems evolving under uncertainty, and **cryptography** tasks such as initializing passwords and keys. Depending on the problem, generators draw either **continuous** values over a real interval like $[0.0, 1.0)$ or **discrete** outcomes from a finite set such as integers.

## Generating random arrays in NumPy

In legacy NumPy code, `np.random.random((3, 3))` returns a $3 \times 3$ array of continuous uniform floats in $[0.0, 1.0)$. Modern NumPy recommends creating an isolated `Generator` instance with `np.random.default_rng()` instead of relying on global random state, which keeps simulations reproducible and thread-safe.

```python title="random_numbers.py"
import numpy as np

# Legacy global API
legacy_mat = np.random.random((3, 3))

# Modern recommended Generator API (seeded for reproducibility)
rng = np.random.default_rng(42)
continuous_mat = rng.random((3, 3))
discrete_rolls = rng.integers(1, 7, size=4)

print(continuous_mat)
print(discrete_rolls)
```

```text title="Output"
[[0.77395605 0.43887844 0.85859792]
 [0.69736803 0.09417735 0.97562235]
 [0.7611397  0.78606431 0.12811363]]
[6 3 4 3]
```

Once generated, random matrices can be passed directly into [matrix linear algebra routines](../matrix-operations-and-linear-systems/) for testing decompositions or solving systems.

:::caution[Common mistake]
Using `np.random.default_rng()` or `np.random.random()` for cryptography or password generation. NumPy's PRNGs are designed for statistical simulation, not security; use Python's `secrets` module for cryptographic keys and passwords.
:::
