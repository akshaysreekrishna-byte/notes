---
title: "D'Alembert's Solution of the Wave Equation"
description: "Derivation of D'Alembert's formula via characteristic coordinates, traveling waves, domain of dependence, and worked examples."
---

On a finite string, reflections at the endpoints force us into infinite Fourier series via [Separation of Variables in Cartesian Coordinates](../separation-of-variables-cartesian/). On an infinite string with no boundaries, waves travel outward freely and the solution takes a closed form directly in terms of the initial data.

We consider the one-dimensional hyperbolic wave equation—see [Classification of Second-Order Linear PDEs](../classification-of-second-order-pdes/) and [Heat Diffusion and Vibration Problems](../heat-diffusion-and-vibration-problems/) for its physical derivation:

$$u_{tt} = c^2 u_{xx}, \qquad -\infty < x < \infty, \quad t > 0$$

Here $u(x,t)$ is the transverse displacement and $c > 0$ is the wave speed. Together with the [Initial and Boundary Conditions](../initial-and-boundary-conditions/) $u(x,0) = f(x)$ and $u_t(x,0) = g(x)$, this initial-value problem has a unique closed-form solution.

:::note[Definition]
**D'Alembert's solution** of $u_{tt} = c^2 u_{xx}$ on $(-\infty, \infty)$ with initial displacement $u(x,0) = f(x)$ and initial velocity $u_t(x,0) = g(x)$ is

$$u(x,t) = \frac{1}{2}\big[f(x-ct) + f(x+ct)\big] + \frac{1}{2c}\int_{x-ct}^{x+ct} g(s)\,ds$$
:::

## Derivation using characteristic coordinates

Factoring $u_{tt} - c^2 u_{xx} = (\partial_t - c\partial_x)(\partial_t + c\partial_x)u = 0$ motivates introducing **characteristic coordinates** that are constant along lines of slope $\pm 1/c$:

$$\xi = x - ct, \qquad \eta = x + ct$$

By the chain rule with $\xi_x = \eta_x = 1$, $\xi_t = -c$, and $\eta_t = c$, the first partial derivatives become $u_x = u_\xi + u_\eta$ and $u_t = -c u_\xi + c u_\eta$. Differentiating again gives:

$$u_{xx} = u_{\xi\xi} + 2u_{\xi\eta} + u_{\eta\eta}, \qquad u_{tt} = c^2\big(u_{\xi\xi} - 2u_{\xi\eta} + u_{\eta\eta}\big)$$

Substituting into $u_{tt} = c^2 u_{xx}$ cancels $u_{\xi\xi}$ and $u_{\eta\eta}$, leaving $-4c^2 u_{\xi\eta} = 0$. Since $c > 0$, we obtain $u_{\xi\eta} = 0$. Integrating with respect to $\eta$ gives $u_\xi = h(\xi)$, and integrating with respect to $\xi$ gives the general solution

$$u(x,t) = \phi(x-ct) + \psi(x+ct)$$

where $\phi$ and $\psi$ are arbitrary twice-differentiable functions.

Applying $u(x,0) = f(x)$ and $u_t(x,0) = -c\phi'(x) + c\psi'(x) = g(x)$ yields two conditions at $t = 0$. Integrating the velocity condition from $0$ to $x$ gives $-\phi(x) + \psi(x) = \frac{1}{c}\int_0^x g(s)\,ds + K$ for a constant $K$. Adding and subtracting with $\phi(x) + \psi(x) = f(x)$ isolates both functions:

$$\phi(x) = \frac{1}{2}f(x) - \frac{1}{2c}\int_0^x g(s)\,ds - \frac{K}{2}, \qquad \psi(x) = \frac{1}{2}f(x) + \frac{1}{2c}\int_0^x g(s)\,ds + \frac{K}{2}$$

Evaluating $\phi$ at $x - ct$ and $\psi$ at $x + ct$ cancels $K$ and merges $\int_{x-ct}^0 g(s)\,ds + \int_0^{x+ct} g(s)\,ds$ into $\int_{x-ct}^{x+ct} g(s)\,ds$, producing D'Alembert's formula.

## Traveling waves and domain of dependence

When $g(x) = 0$, the solution is $u(x,t) = \frac{1}{2}f(x-ct) + \frac{1}{2}f(x+ct)$. The first term stays constant along $x - ct = \text{const}$, so half the initial profile travels forward (rightward) at speed $c$. The second term stays constant along $x + ct = \text{const}$, traveling backward (leftward) at speed $c$.

The value $u(x,t)$ depends only on $f$ at $x - ct$ and $x + ct$, and on $g$ over the closed interval $[x-ct, x+ct]$ where the two characteristics through $(x,t)$ meet the $x$-axis. This interval $[x-ct, x+ct]$ is the **domain of dependence** of $(x,t)$; initial data outside it cannot affect $(x,t)$ because disturbances travel at speed $c$.

![Characteristic triangle and domain of dependence in the xt-plane](./images/dalemberts-solution-wave-equation-dalembert-domain-of-dependence.jpg)

## Worked examples

The two examples below illustrate zero and non-zero initial velocity.

### Example 1: Zero initial velocity

Solve $u_{tt} = 9 u_{xx}$ on $(-\infty, \infty)$ with $u(x,0) = \sin(2x)$ and $u_t(x,0) = 0$.

Here $c^2 = 9$ so $c = 3$, $f(x) = \sin(2x)$, and $g(x) = 0$. Substituting into D'Alembert's formula gives

$$u(x,t) = \frac{1}{2}\big[\sin(2(x-3t)) + \sin(2(x+3t))\big] = \sin(2x)\cos(6t)$$

### Example 2: Non-zero initial velocity

Solve $u_{tt} = 4 u_{xx}$ on $(-\infty, \infty)$ with $u(x,0) = x^2$ and $u_t(x,0) = \cos x$, and find $u(0, \pi/4)$.

With $c = 2$, $f(x) = x^2$, and $g(x) = \cos x$, D'Alembert's formula gives:

$$u(x,t) = \frac{1}{2}\big[(x-2t)^2 + (x+2t)^2\big] + \frac{1}{4}\int_{x-2t}^{x+2t} \cos s\,ds = x^2 + 4t^2 + \frac{1}{2}\cos x \sin(2t)$$

Evaluating at $x = 0$ and $t = \pi/4$ yields $u(0, \pi/4) = \frac{\pi^2}{4} + \frac{1}{2}$.

## Where students lose marks

Examiners commonly deduct marks for wave-speed and chain-rule slips.

:::caution[Common mistake]
Substituting $c^2$ instead of $c$ into $x \pm ct$ and $\frac{1}{2c}$. In $u_{tt} = 9 u_{xx}$, the wave speed is $c = 3$, not $9$, so the shifts are $x \pm 3t$ and the prefactor is $\frac{1}{6}$.
:::

- **Dropping $c$ in the time derivative:** differentiating $\phi(x-ct)$ with respect to $t$ produces $-c\phi'(x-ct)$, not $-\phi'(x-ct)$.
- **Applying the infinite-domain formula to a bounded string:** on $0 \le x \le L$, reflections occur at the boundaries, so use separation of variables unless you extend $f$ and $g$ symmetrically.
