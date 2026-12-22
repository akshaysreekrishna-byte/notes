---
title: "One-Dimensional Diffusion Equation by Separation of Variables"
description: "Solving the 1D heat diffusion equation via separation of variables under Dirichlet, insulated Neumann, and non-zero boundary conditions."
---

The one-dimensional diffusion equation governs temperature $u(x,t)$ along a uniform rod of length $L$:

$$u_t = c^2 u_{xx}, \qquad 0 < x < L,\; t > 0$$

Here $c^2$ (often written $\alpha$) is the positive thermal diffusivity; see [Heat Diffusion and Vibration Problems](../heat-diffusion-and-vibration-problems/) for its physical derivation. Because the equation is linear and homogeneous, separation of variables expresses $u(x,t)$ as a sum of decaying spatial modes matching any initial temperature $u(x,0) = f(x)$. For the wave and Laplace equations, see [Separation of Variables in Cartesian Coordinates](../separation-of-variables-cartesian/).

## Separating variables and exponential decay

Assume a separable product $u(x,t) = X(x)T(t)$. Substituting into $u_t = c^2 u_{xx}$ and dividing by $c^2 X(x)T(t)$ separates the variables:

$$\frac{T'(t)}{c^2 T(t)} = \frac{X''(x)}{X(x)} = \lambda$$

Because each side depends on a different variable, both equal a separation constant $\lambda$, giving $X'' - \lambda X = 0$ and $T' - c^2 \lambda T = 0$. The sign of $\lambda$ determines the physical behavior.

- **Positive ($\lambda = +p^2$, $p > 0$):** $X(x) = Ae^{px} + Be^{-px}$ cannot satisfy homogeneous boundary conditions non-trivially, and $T(t) = Ce^{c^2 p^2 t}$ grows without bound as $t \to \infty$.
- **Zero ($\lambda = 0$):** $X(x) = Ax + B$ and constant $T(t) = C$ vanish for fixed-zero ends, but supply the constant equilibrium mode for insulated ends.
- **Negative ($\lambda = -p^2$, $p > 0$):** $X(x) = A\cos(px) + B\sin(px)$ oscillates in space while $T(t) = Ce^{-c^2 p^2 t}$ gives the exponential decay factor $e^{-c^2 p^2 t}$.

## Homogeneous Dirichlet and Neumann boundaries

The [Initial and Boundary Conditions](../initial-and-boundary-conditions/) at $x = 0$ and $x = L$ select the eigenvalues $p_n$ and Fourier series basis.

### Zero-temperature Dirichlet ends

When $u(0,t) = u(L,t) = 0$, we require $X(0) = X(L) = 0$. For $\lambda = -p^2$, $X(0) = A = 0$ leaves $X(x) = B\sin(px)$, and $X(L) = B\sin(pL) = 0$ forces $p_n = n\pi / L$ ($n = 1, 2, 3, \dots$). Superposing modes to match $u(x,0) = f(x)$ gives a half-range Fourier sine series:

$$u(x,t) = \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L}\, e^{-c^2 (n\pi/L)^2 t}, \qquad b_n = \frac{2}{L}\int_0^L f(x)\sin\frac{n\pi x}{L}\,dx$$

### Insulated Neumann ends

Insulated ends prevent heat flux, so $u_x(0,t) = u_x(L,t) = 0$ and $X'(0) = X'(L) = 0$. Here $\lambda = 0$ yields $X'(x) = A = 0$ with constant $X(x) = B$, while $\lambda = -p^2$ gives $X'(0) = pB = 0$ and $X'(L) = -pA\sin(pL) = 0$, so $p_n = n\pi / L$. Combining the constant and cosine modes yields a half-range Fourier cosine series:

$$u(x,t) = \frac{a_0}{2} + \sum_{n=1}^{\infty} a_n \cos\frac{n\pi x}{L}\, e^{-c^2 (n\pi/L)^2 t}$$

Here $a_0 = \frac{2}{L}\int_0^L f(x)\,dx$ and $a_n = \frac{2}{L}\int_0^L f(x)\cos\frac{n\pi x}{L}\,dx$. As $t \to \infty$, $u(x,t)$ approaches the uniform average temperature $a_0 / 2$.

### Worked example: insulated rod

Solve $u_t = c^2 u_{xx}$ on $0 < x < L$ with $u_x(0,t) = u_x(L,t) = 0$ and $u(x,0) = x$. First, $a_0 = \frac{2}{L}\int_0^L x\,dx = L$, so $\frac{a_0}{2} = \frac{L}{2}$. Integrating by parts for $n \ge 1$ gives:

$$a_n = \frac{2}{L}\int_0^L x\cos\frac{n\pi x}{L}\,dx = \frac{2L}{n^2\pi^2}\left((-1)^n - 1\right)$$

Even $n$ give $a_n = 0$, while odd $n = 2k - 1$ ($k \ge 1$) give $a_{2k-1} = -\frac{4L}{(2k-1)^2\pi^2}$:

$$u(x,t) = \frac{L}{2} - \frac{4L}{\pi^2}\sum_{k=1}^{\infty} \frac{1}{(2k-1)^2}\cos\frac{(2k-1)\pi x}{L}\, e^{-c^2(2k-1)^2\pi^2 t / L^2}$$

## Non-zero boundary temperatures

When $u(0,t) = T_1$ and $u(L,t) = T_2$ are non-zero constants, separated modes cannot maintain fixed non-zero ends as $t$ varies. Decompose $u(x,t) = u_s(x) + v(x,t)$ into a steady-state profile $u_s(x)$ and a transient correction $v(x,t)$. Setting $u_t = 0$ gives $u_s'' = 0$ with $u_s(0) = T_1$ and $u_s(L) = T_2$, yielding $u_s(x) = T_1 + \frac{T_2 - T_1}{L}x$. Then $v(x,t)$ satisfies $v_t = c^2 v_{xx}$, homogeneous boundaries $v(0,t) = v(L,t) = 0$, and $v(x,0) = f(x) - u_s(x)$.

### Worked example: non-zero end temperatures

A rod of length $L = 10\text{ cm}$ with $c^2 = 1\text{ cm}^2/\text{s}$ starts at $u(x,0) = 0^\circ\text{C}$, with ends held at $u(0,t) = 20^\circ\text{C}$ and $u(10,t) = 60^\circ\text{C}$. The steady-state profile is $u_s(x) = 20 + \frac{60 - 20}{10}x = 20 + 4x$. Thus $v(x,t) = u(x,t) - (20 + 4x)$ satisfies $v_t = v_{xx}$, $v(0,t) = v(10,t) = 0$, and $v(x,0) = -20 - 4x$. Integrating by parts gives its sine coefficients:

$$b_n = \frac{2}{10}\int_0^{10} (-20 - 4x)\sin\frac{n\pi x}{10}\,dx = \frac{120(-1)^n - 40}{n\pi}$$

Adding steady and transient parts yields:

$$u(x,t) = 20 + 4x + \sum_{n=1}^{\infty} \frac{120(-1)^n - 40}{n\pi}\sin\frac{n\pi x}{10}\, e^{-(n\pi/10)^2 t}$$

:::caution[Common mistake]
In insulated-rod problems, omitting $\frac{a_0}{2}$ makes the solution decay to $0$ instead of the average initial temperature. In non-zero Dirichlet problems, integrating $f(x)$ instead of $f(x) - u_s(x)$ violates the initial condition at $t = 0$.
:::
