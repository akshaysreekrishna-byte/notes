---
title: "Fitting Polynomials with NumPy"
description: "How NumPy fits least-squares polynomials with np.polyfit, builds evaluation grids with np.linspace, and evaluates curves with np.polyval."
---

Measured data rarely follows a straight line or passes exactly through a model. Instead of [solving exact linear systems](../matrix-operations-and-linear-systems/), NumPy fits a smooth polynomial curve by minimizing the sum of squared vertical errors across all points.

:::note[Definition]
**Least-squares polynomial fitting** finds the coefficients of a degree-$d$ polynomial $p(x) = c_0 x^d + c_1 x^{d-1} + \dots + c_d$ that minimizes $\sum_i (y_i - p(x_i))^2$.
:::

## Core functions and degree selection

NumPy splits curve fitting into three functions covering linear ($d=1$), quadratic ($d=2$), cubic ($d=3$), and quartic ($d=4$) models. Choosing $d$ balances capturing curvature against fitting noise.

- **`np.polyfit(x, y, deg)`:** fits a polynomial of degree `deg` by least squares and returns coefficients ordered from highest power to constant term.
- **`np.linspace(start, stop, num)`:** generates `num` evenly spaced points across the closed interval `[start, stop]` to form a smooth evaluation grid.
- **`np.polyval(coefs, x)`:** evaluates the polynomial defined by `coefs` at every point in `x`.

## Worked cubic fit example

The script below fits a cubic polynomial to six observations, creates a dense 60-point grid with `np.linspace`, and evaluates the curve with `np.polyval`.

```python title="polyfit_demo.py"
import numpy as np

x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([1.0, 1.9, 5.1, 14.2, 32.8, 63.5])

coefs = np.polyfit(x, y, 3)  # degree 3 = cubic
grid = np.linspace(x.min(), x.max(), num=len(x) * 10)
curve = np.polyval(coefs, grid)

print("Coefficients:", np.round(coefs, 3))
print("First 3 curve values:", np.round(curve[:3], 3))
```

```text title="Output"
Coefficients: [ 0.554 -0.392  0.619  1.032]
First 3 curve values: [1.032 1.082 1.128]
```

:::caution[Common mistake]
Do not confuse the degree argument with the number of coefficients. Passing `3` fits a **cubic** polynomial (4 coefficients), not a quartic ("4 degrees") polynomial, and `coefs[0]` is always the highest-degree term.
:::
