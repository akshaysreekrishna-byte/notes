---
title: "Fitting Polynomials with NumPy"
description: "Least-squares polynomial curve fitting, grid generation, and evaluation using np.polyfit, np.linspace, and np.polyval."
---

When experimental measurements contain noise or outnumber the model parameters, no polynomial passes through every point exactly. Instead of solving an exact square system as in [Determinant, Rank, Inverse, and Linear Systems](../matrix-operations-and-linear-systems/), **least-squares polynomial fitting** chooses a degree-$d$ polynomial $p(x) = c_0 x^d + c_1 x^{d-1} + \dots + c_d$ that minimizes the sum of squared vertical errors between predicted and observed values. Common choices include linear ($d=1$), quadratic ($d=2$), cubic ($d=3$), and quartic ($d=4$) curves; selecting $d$ balances underfitting against overfitting to noise.

## Workflow with polyfit, linspace, and polyval

NumPy splits polynomial fitting and evaluation into three functions that operate on 1D arrays.

- **`np.polyfit(x, y, deg)`:** Computes the least-squares coefficients for a polynomial of degree `deg`, returned in descending power order from $x^{\text{deg}}$ down to the constant term.
- **`np.linspace(start, stop, num)`:** Generates `num` equally spaced values across the closed interval `[start, stop]`, creating a smooth grid between `x.min()` and `x.max()`.
- **`np.polyval(coefs, x)`:** Evaluates the polynomial defined by `coefs` at every point in `x`, producing fitted values ready for prediction or plotting.

## Worked example: fitting a cubic trend

Consider noisy observations near $y = x^3 + 1$. Fitting with `deg=3` produces a cubic curve whose coefficients are approximately `[1.007, -0.038, 0.035, 1.013]`.

```python
import numpy as np

x = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
y = np.array([1.0, 2.1, 8.8, 28.2, 64.9, 126.2])

coefs = np.polyfit(x, y, 3)  # degree 3 = cubic (not 4 degrees)
grid = np.linspace(x.min(), x.max(), num=6)
fitted = np.polyval(coefs, grid)
```

Evaluating `fitted` yields `[1.013, 2.018, 8.992, 27.979, 65.025, 126.172]`, smoothly recovering the cubic trend across the interval.

:::caution[Common mistake]
Lecture slides sometimes label `np.polyfit(x, y, 3)` as a "4 degrees" fit because it returns four coefficients. The argument `deg=3` specifies a **cubic** (degree 3) polynomial; a degree-4 (quartic) fit returns five coefficients.
:::
