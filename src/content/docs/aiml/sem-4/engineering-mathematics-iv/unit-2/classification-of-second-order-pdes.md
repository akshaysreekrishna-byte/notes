---
title: "Classification of Second-Order Linear PDEs"
description: "How second-order linear PDEs in two variables are classified as elliptic, parabolic, or hyperbolic using the discriminant B^2 - 4AC."
---

Second-order linear partial differential equations govern equilibrium states, diffusion processes, and propagating waves across physics and engineering. Although their formulas look similar on paper, their solutions behave differently depending on the highest-order derivatives. Classifying an equation tells you whether disturbances travel along sharp fronts or smooth out immediately, guiding both numerical solvers and the [Initial and Boundary Conditions](../initial-and-boundary-conditions/) needed for a well-posed problem.

:::note[Definition]
A second-order partial differential equation in $x$ and $y$ is **linear** when $u$ and all of its partial derivatives appear only to the first power and are never multiplied together.
:::

## General form and the discriminant

The standard form of a second-order linear PDE for $u(x, y)$ is:

$$A(x,y) u_{xx} + B(x,y) u_{xy} + C(x,y) u_{yy} + D(x,y) u_x + E(x,y) u_y + F(x,y) u = G(x,y)$$

Here $A, B, C, D, E, F$, and $G$ are constants or functions of $x$ and $y$, with at least one of $A, B$, or $C$ nonzero. When $u = u(x, t)$, time $t$ replaces $y$, so $u_{xy}$ and $u_{yy}$ become $u_{xt}$ and $u_{tt}$. Only the **principal part** $A u_{xx} + B u_{xy} + C u_{yy}$ determines the type; lower-order terms and $G$ have no effect.

Why only $A, B$, and $C$ matter comes from the **characteristic quadratic equation** $A (dy/dx)^2 - B (dy/dx) + C = 0$, whose roots give the slopes of characteristic curves along which derivative jumps can propagate:

$$\frac{dy}{dx} = \frac{B \pm \sqrt{B^2 - 4AC}}{2A}$$

By analogy with conic sections, the sign of the **discriminant** $\Delta = B^2 - 4AC$ counts the real characteristic families at $(x, y)$:

- **Hyperbolic ($\Delta > 0$):** Two distinct real characteristic families exist, so signals travel along finite-speed fronts without immediately affecting distant points.
- **Parabolic ($\Delta = 0$):** One repeated real characteristic family exists, causing irreversible smoothing along a preferred direction such as forward time.
- **Elliptic ($\Delta < 0$):** No real characteristic curves exist because the roots are complex conjugates, so any boundary change affects every interior point instantaneously.

```mermaid
flowchart TD
    S["Extract A, B, C from principal part"] --> D["Compute Delta = B^2 - 4AC"]
    D -->|"Delta > 0"| H["Hyperbolic (2 real characteristics)"]
    D -->|"Delta = 0"| P["Parabolic (1 real characteristic)"]
    D -->|"Delta < 0"| E["Elliptic (0 real characteristics)"]
```

## Physical archetypes and comparison

The canonical equations from [Heat Diffusion and Vibration Problems](../heat-diffusion-and-vibration-problems/) realize all three types using a positive constant $c^2$. Rewriting each PDE in standard form exposes $A$, $B$, and $C$, and determines which method—[D'Alembert's Solution of the Wave Equation](../dalemberts-solution-wave-equation/), [Separation of Variables in Cartesian Coordinates](../separation-of-variables-cartesian/), or [One-Dimensional Diffusion Equation by Separation of Variables](../one-dimensional-diffusion-equation/)—solves it.

| Type | Discriminant $\Delta$ | Standard form and $(A, B, C)$ | Physical archetype |
|---|---|---|---|
| Elliptic | $B^2 - 4AC = -4 < 0$ | $u_{xx} + u_{yy} = 0$ or $f(x, y)$; $(1, 0, 1)$ | Laplace and Poisson equations |
| Parabolic | $B^2 - 4AC = 0$ | $c^2 u_{xx} - u_t = 0$; $(c^2, 0, 0)$ | 1D heat/diffusion equation |
| Hyperbolic | $B^2 - 4AC = 4c^2 > 0$ | $c^2 u_{xx} - u_{tt} = 0$; $(c^2, 0, -1)$ | 1D wave equation |

Notice that $u_t = c^2 u_{xx}$ has $C = 0$ because no $u_{tt}$ term appears, whereas $u_{tt} = c^2 u_{xx}$ moves $u_{tt}$ to the left-hand side so $C = -1$ and $\Delta = 4c^2 > 0$.

## Classifying constant and variable-coefficient PDEs

Constant-coefficient PDEs keep one type everywhere. Variable-coefficient PDEs have $\Delta(x, y)$ depending on position, so they can switch type across curves in the $xy$-plane.

### Worked example 1: Constant-coefficient PDE

Classify $2 u_{xx} - 5 u_{xy} + 2 u_{yy} + 3 u_x - u = e^x$.

**Step 1.** Read the principal coefficients and ignore lower-order terms: $A = 2$, $B = -5$, and $C = 2$.

**Step 2.** Compute $\Delta = (-5)^2 - 4(2)(2) = 25 - 16 = 9 > 0$.

**Answer:** The equation is **hyperbolic** throughout the $xy$-plane.

### Worked example 2: Tricomi's equation (mixed type)

Classify Tricomi's equation $y u_{xx} + u_{yy} = 0$, which models transonic flow near the speed of sound.

**Step 1.** Identify $A = y$, $B = 0$, and $C = 1$, giving $\Delta(x, y) = 0^2 - 4(y)(1) = -4y$.

**Step 2.** Test each sign region of $-4y$:
- For $y > 0$, $\Delta = -4y < 0$, so the PDE is **elliptic** in the upper half-plane.
- Along $y = 0$, $\Delta = 0$, so it is **parabolic** on the $x$-axis.
- For $y < 0$, $\Delta = -4y > 0$, so it is **hyperbolic** in the lower half-plane.

### Worked example 3: Regions bounded by a curve

Classify $x u_{xx} + 2 u_{xy} + y u_{yy} = 0$ across the $xy$-plane.

**Step 1.** Here $A = x$, $B = 2$, and $C = y$, so $\Delta(x, y) = 2^2 - 4xy = 4(1 - xy)$.

**Step 2.** Classify by the sign of $1 - xy$:
- Where $xy < 1$ (second and fourth quadrants plus the region between the hyperbola branches), $\Delta > 0$, so the PDE is **hyperbolic**.
- Along the hyperbola $xy = 1$, $\Delta = 0$, so the PDE is **parabolic**.
- Where $xy > 1$ (beyond the branches of $xy = 1$ in the first and third quadrants), $\Delta < 0$, so the PDE is **elliptic**.

:::caution[Common mistake]
Students often test $B^2 - AC$ instead of $B^2 - 4AC$ after memorizing the formula from textbooks that write $2B u_{xy}$ in the standard form. Always check whether $B$ multiplies $u_{xy}$ directly (use $B^2 - 4AC$) or $2 u_{xy}$ (use $B^2 - AC$), and keep the minus sign when moving $u_t$ or $u_{tt}$ to the left-hand side.
:::
