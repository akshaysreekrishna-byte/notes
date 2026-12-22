---
title: "Generating Random Numbers with NumPy"
description: "How NumPy generates reproducible pseudorandom numbers using the modern Generator API and legacy functions."
---

Data science workflows rely on pseudorandom numbers for train-test splitting, bootstrapping, and Monte Carlo simulation. Because algorithms generate these sequences deterministically from an initial integer called a **seed**, fixing the seed guarantees **reproducibility** across runs and machines.

## Modern Generator API versus legacy functions

NumPy provides two interfaces: the modern `Generator` object created by `np.random.default_rng(seed)`, and legacy functions directly on `np.random`. Calling `np.random.seed(42)` mutates a single global stream, so unrelated library calls can alter your sequence. A `Generator` instance keeps an isolated state, making code safer and faster.

| Task | Modern `Generator` (`rng`) | Legacy `np.random` |
|---|---|---|
| Uniform floats in $[0, 1)$ | `rng.random(size)` | `np.random.rand(d0, d1)` |
| Uniform floats in $[a, b)$ | `rng.uniform(a, b, size)` | `np.random.uniform(a, b, size)` |
| Random integers in $[a, b)$ | `rng.integers(a, b, size)` | `np.random.randint(a, b, size)` |
| Standard or general normal | `rng.normal(loc, scale, size)` | `np.random.randn(d0)` / `normal` |
| Random sample from array | `rng.choice(arr, size, replace)` | `np.random.choice(arr, size)` |
| Reorder array in place or copy | `rng.shuffle(x)` / `rng.permutation(x)` | `np.random.shuffle(x)` / `permutation(x)` |

## Concrete example

The following script creates a seeded generator, samples integers, uniform floats, normal values, and categorical choices, and returns a shuffled copy without modifying the input list. Matrix decompositions and linear solves are covered separately in [Determinant, Rank, Inverse, and Linear Systems](../matrix-operations-and-linear-systems/).

```python
import numpy as np

rng = np.random.default_rng(42)
ints = rng.integers(0, 10, size=4)                         # array([0, 7, 6, 4])
floats = rng.random(3).round(3)                            # array([0.859, 0.697, 0.094])
norms = rng.normal(0, 1, size=3).round(3)                  # array([-1.302,  0.128, -0.316])
unif = rng.uniform(1, 5, size=3).round(3)                  # array([1.512, 2.802, 2.483])
picks = rng.choice(["a", "b", "c"], size=2, replace=False) # array(['a', 'c'], dtype='<U1')
perm = rng.permutation([1, 2, 3, 4])                       # array([1, 4, 3, 2])
```

:::caution[Common mistake]
Calling `rng.shuffle(x)` returns `None` and mutates `x` in place, whereas `rng.permutation(x)` leaves `x` unchanged and returns a new shuffled array.
:::
