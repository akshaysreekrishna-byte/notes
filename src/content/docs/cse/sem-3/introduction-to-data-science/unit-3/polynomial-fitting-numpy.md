---
title: "Fitting Polynomials with NumPy"
description: "How to fit, evaluate, and select the degree of polynomials using NumPy's legacy and modern polynomial APIs."
---

Polynomial fitting approximates a nonlinear relationship between input $x$ and noisy target $y$ with a degree-$d$ polynomial $p(x)$ that minimizes the sum of squared residuals $\sum_i (y_i - p(x_i))^2$. Unlike solving exact linear equations in [Determinant, Rank, Inverse, and Linear Systems](../matrix-operations-and-linear-systems/), least-squares fitting handles overdetermined data with more observations than coefficients, allowing trend extraction and smooth prediction between measured points.

## Fitting and evaluating in NumPy

NumPy provides two interfaces that order polynomial coefficients in opposite directions. The legacy `np.polyfit(x, y, deg)` function returns coefficients from the highest power down to the constant term, which you can evaluate with `np.polyval(coeffs, x_new)` or wrap into a callable `np.poly1d(coeffs)` object. For new code, NumPy recommends `numpy.polynomial.Polynomial.fit(x, y, deg)`, which scales the domain for better numerical stability and stores coefficients in ascending power order ($c_0 + c_1 x + c_2 x^2$) once `.convert()` is called.

```python
import numpy as np
from numpy.polynomial import Polynomial

x = np.array([0.0, 1.0, 2.0, 3.0])
y = np.array([1.1, 2.9, 9.1, 18.9])

coeffs = np.polyfit(x, y, 2)       # [ 2.   -0.04  1.06]
y_hat = np.polyval(coeffs, 2.5)    # 13.46
p = np.poly1d(coeffs)              # p(2.5) -> 13.46

poly = Polynomial.fit(x, y, 2).convert()
print(poly.coef)                   # [ 1.06 -0.04  2.  ]
print(round(poly(2.5), 2))         # 13.46
```

## Choosing the polynomial degree

Selecting the degree $d$ balances capturing the underlying trend against fitting measurement noise. A degree that is too low underfits curved data and leaves large residuals, whereas raising $d$ toward $n - 1$ for $n$ data points causes overfitting: the curve passes through every point, swings wildly between observations, and generalizes poorly to unseen inputs.
