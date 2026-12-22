---
title: "Separation of Variables in Cartesian Coordinates"
description: "How separation of variables reduces linear homogeneous PDEs to ODEs, selects eigenvalues from boundary conditions, and solves the finite wave and 2D Laplace equations."
---

Bounded systems like a clamped string or heated rectangular plate cannot be solved as infinite domains. Unlike [D'Alembert's Solution of the Wave Equation](../dalemberts-solution-wave-equation/), finite domains impose [Initial and Boundary Conditions](../initial-and-boundary-conditions/) at fixed walls. The **separation of variables** method solves linear homogeneous PDEs on Cartesian domains by splitting one PDE into ordinary differential equations (ODEs), one per variable. For transient heat flow, see [One-Dimensional Diffusion Equation by Separation of Variables](../one-dimensional-diffusion-equation/).

:::note[Definition]
**Separation of variables** assumes $u(x,t) = X(x)T(t)$ or $u(x,y) = X(x)Y(y)$ so each variable isolates onto one side and equals a **separation constant** $\lambda$.
:::

## Separating the PDE and testing $\lambda$

Substituting the product form into a linear homogeneous PDE and dividing through isolates $x$-terms on one side and $t$- (or $y$-) terms on the other. Because independent variables change freely, both sides must equal a constant $\lambda$.

Test the spatial ODE $X'' - \lambda X = 0$ on $0 < x < L$ with $X(0) = X(L) = 0$.

| $\lambda$ sign | Solution $X(x)$ | Applying $X(0) = X(L) = 0$ | Outcome |
|---|---|---|---|
| $\lambda = +p^2 > 0$ | $c_1 \cosh(px) + c_2 \sinh(px)$ | $c_1 = 0$, $c_2 \sinh(pL) = 0 \implies c_2 = 0$ | Trivial $X = 0$ |
| $\lambda = 0$ | $c_1 x + c_2$ | $c_2 = 0$, $c_1 L = 0 \implies c_1 = 0$ | Trivial $X = 0$ |
| $\lambda = -p^2 < 0$ | $c_1 \cos(px) + c_2 \sin(px)$ | $c_1 = 0$, $c_2 \sin(pL) = 0$ | Non-trivial for $p_n = n\pi/L$ |

Exponential and linear curves pinned at two points vanish identically, leaving $u \equiv 0$, which cannot match non-zero data. Only $\lambda = -p^2$ ($p > 0$) yields **eigenvalues** $p_n = n\pi/L$ and **eigenfunctions** $X_n(x) = \sin(n\pi x/L)$ ($n \ge 1$).

## Finite 1D wave equation with fixed ends

A taut string of length $L$ obeys $u_{tt} = c^2 u_{xx}$ ($0 < x < L$, $t > 0$) with $u(0,t) = u(L,t) = 0$, $u(x,0) = f(x)$, and $u_t(x,0) = g(x)$. Setting $u = X(x)T(t)$ gives:

$$
\frac{X''(x)}{X(x)} = \frac{T''(t)}{c^2 T(t)} = \lambda
$$

Since $X(0) = X(L) = 0$ forces $\lambda = -p_n^2$ ($p_n = n\pi/L$), solving $T'' + c^2 p_n^2 T = 0$ and summing modes by superposition yields:

$$
u(x,t) = \sum_{n=1}^{\infty} \left( A_n \cos\frac{n\pi c t}{L} + B_n \sin\frac{n\pi c t}{L} \right) \sin\frac{n\pi x}{L}
$$

Matching $u(x,0) = f(x)$ and $u_t(x,0) = g(x)$ via half-range Fourier sine series gives:

$$
A_n = \frac{2}{L} \int_0^L f(x)\sin\frac{n\pi x}{L}\,dx, \qquad B_n = \frac{2}{n\pi c} \int_0^L g(x)\sin\frac{n\pi x}{L}\,dx
$$

### Worked example: string released from rest

A string with $L = 1\text{ m}$ and $c = 2\text{ m/s}$ has $u(0,t) = u(1,t) = 0$, $u(x,0) = x(1 - x)$, and $u_t(x,0) = 0$. Find $u(x,t)$.

**Step 1.** Because $g(x) = 0$, $B_n = 0$ for all $n$. With $L = 1$ and $c = 2$, modes take the form $\cos(2n\pi t)\sin(n\pi x)$.

**Step 2.** Integrating $A_n = 2\int_0^1 (x - x^2)\sin(n\pi x)\,dx$ by parts twice gives $A_n = 4\bigl(1 - (-1)^n\bigr)/(n^3\pi^3)$, so $A_n = 0$ for even $n$ and $A_{2k-1} = 8/\bigl((2k-1)^3\pi^3\bigr)$ for $n = 2k - 1$ ($k \ge 1$).

**Answer:** $u(x,t) = \dfrac{8}{\pi^3}\sum_{k=1}^{\infty}\dfrac{1}{(2k-1)^3}\cos\bigl(2(2k-1)\pi t\bigr)\sin\bigl((2k-1)\pi x\bigr)$.

## 2D steady-state Laplace equation on a rectangle

Steady-state temperature on $0 < x < a$, $0 < y < b$ satisfies $u_{xx} + u_{yy} = 0$ (see [Classification of Second-Order Linear PDEs](../classification-of-second-order-pdes/)). Setting $u(x,y) = X(x)Y(y)$ gives:

$$
\frac{X''(x)}{X(x)} = -\frac{Y''(y)}{Y(y)} = \lambda
$$

Assign $\lambda = -p^2$ to the coordinate with zero values on both opposite edges, giving sine eigenfunctions there and hyperbolic functions ($\cosh$, $\sinh$) in the other coordinate to match the non-zero edge.

![Rectangular domain for the 2D Laplace equation with zero values on three edges and f(x) on the top edge](./images/separation-of-variables-cartesian-laplace-rectangle-bcs.jpg)

### Worked example: rectangular plate with one heated edge

Solve $u_{xx} + u_{yy} = 0$ on $0 < x < 2$, $0 < y < 1$ with $u(0,y) = u(2,y) = 0$, $u(x,0) = 0$, and $u(x,1) = 10\sin(\pi x)$.

**Step 1.** Zero ends at $x = 0$ and $x = 2$ set $\lambda = -p^2$, giving $p_n = n\pi/2$ and $X_n(x) = \sin(n\pi x/2)$.

**Step 2.** Then $Y'' - p_n^2 Y = 0$ gives $Y_n(y) = c_1\cosh(n\pi y/2) + c_2\sinh(n\pi y/2)$. Since $u(x,0) = 0$, $c_1 = 0$, so $u(x,y) = \sum_{n=1}^{\infty} B_n \sinh(n\pi y/2)\sin(n\pi x/2)$.

**Step 3.** At $y = 1$, matching $\sum_{n=1}^{\infty} B_n \sinh(n\pi/2)\sin(n\pi x/2) = 10\sin(\pi x)$ gives $B_2 \sinh(\pi) = 10$ and $B_n = 0$ ($n \neq 2$).

**Answer:** $u(x,y) = 10\sinh(\pi y)\sin(\pi x)/\sinh(\pi)$.

## Where students lose marks

Examiners deduct marks when students apply formulas without checking which boundaries are homogeneous.

:::caution[Common mistake]
Do not assign $\lambda = -p^2$ to $x$ automatically in Laplace's equation. When zero conditions lie on $y = 0$ and $y = b$, $y$ carries $\sin(n\pi y/b)$ while $x$ carries $\sinh$ and $\cosh$; reversing the sign forces $u \equiv 0$.
:::

Students also lose marks by omitting the proof that $\lambda = 0$ and $\lambda > 0$ give trivial solutions, dropping $n\pi c/L$ from $B_n$ after differentiating $u(x,t)$, and forgetting to divide by $\sinh(n\pi b/a)$ when matching $u(x,b) = f(x)$.
