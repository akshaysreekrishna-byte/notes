---
title: "Solutions of First-Order Linear PDEs (Lagrange's Method)"
description: "How to solve first-order linear partial differential equations of the form Pp + Qq = R using Lagrange's auxiliary equations, grouping, and multipliers."
---

Many transport and conservation laws yield first-order partial differential equations whose partial derivatives appear linearly. Solving for $z = z(x, y)$ directly is difficult because changes in $x$ and $y$ are coupled. **Lagrange's method** converts the PDE into ordinary differential equations along characteristic curves whose solutions form the general surface. For notation, classification, and formation of PDEs, see [Definition, Classification, and Formation of PDEs](../definition-and-formation-of-pdes/).

:::note[Definition]
A **Lagrange's first-order linear PDE** (quasi-linear in $z$) has the standard form

$$
P(x, y, z)p + Q(x, y, z)q = R(x, y, z)
$$

where $z = z(x, y)$, $p = \frac{\partial z}{\partial x}$, $q = \frac{\partial z}{\partial y}$, and $P, Q, R$ depend only on $x, y, z$.
:::

## How Lagrange's auxiliary equations arise

Suppose $u(x, y, z) = c_1$ implicitly defines a solution surface $z(x, y)$. Differentiating partially with respect to $x$ and $y$ gives $\frac{\partial u}{\partial x} + \frac{\partial u}{\partial z}p = 0$ and $\frac{\partial u}{\partial y} + \frac{\partial u}{\partial z}q = 0$. Substituting $p = -\frac{\partial u/\partial x}{\partial u/\partial z}$ and $q = -\frac{\partial u/\partial y}{\partial u/\partial z}$ (where $\frac{\partial u}{\partial z} \neq 0$) into $Pp + Qq = R$ yields:

$$
P\frac{\partial u}{\partial x} + Q\frac{\partial u}{\partial y} + R\frac{\partial u}{\partial z} = 0
$$

Geometrically, $(P, Q, R)$ is perpendicular to the surface normal $\left(\frac{\partial u}{\partial x}, \frac{\partial u}{\partial y}, \frac{\partial u}{\partial z}\right)$, so $(P, Q, R)$ is tangent to the surface everywhere. Any curve whose tangent $(dx, dy, dz)$ follows $(P, Q, R)$ lies on the integral surface, giving **Lagrange's auxiliary (subsidiary) equations**:

$$
\frac{dx}{P} = \frac{dy}{Q} = \frac{dz}{R}
$$

Solving these produces two functionally independent integrals $u(x, y, z) = c_1$ and $v(x, y, z) = c_2$, where $u$ cannot be written as a function of $v$ alone. Combining them with an arbitrary differentiable function $\phi$ or $f$ gives the **general solution**:

$$
\phi(u, v) = 0 \qquad \text{or} \qquad u = f(v)
$$

```mermaid
flowchart TD
    A["Write Pp + Qq = R"] --> B["Form dx/P = dy/Q = dz/R"]
    B --> C{"Two ratios separate?"}
    C -->|"Yes"| D["Group pairs for u, v"]
    C -->|"No"| E["Find multipliers l, m, n"]
    D --> F["Check second integral"]
    E --> G["Solve l dx + m dy + n dz = 0"]
    F --> H["Write phi(u, v) = 0"]
    G --> H
```

## Method of Grouping

In the **Method of Grouping**, pick two ratios from $\frac{dx}{P} = \frac{dy}{Q} = \frac{dz}{R}$ in which the third variable is absent or cancels out. Integrating gives $u(x, y, z) = c_1$, and repeating with another pair gives $v(x, y, z) = c_2$.

### Worked example: solving by grouping

Solve $yzp + xzq = xy$. Here $P = yz$, $Q = xz$, and $R = xy$, so the auxiliary equations are $\frac{dx}{yz} = \frac{dy}{xz} = \frac{dz}{xy}$.

**Step 1.** Group the first two ratios and cancel $z$: $\frac{dx}{yz} = \frac{dy}{xz} \implies x\,dx = y\,dy$. Integrating gives $u = x^2 - y^2 = c_1$.

**Step 2.** Group the first and third ratios and cancel $y$: $\frac{dx}{yz} = \frac{dz}{xy} \implies x\,dx = z\,dz$. Integrating gives $v = x^2 - z^2 = c_2$. Since $u$ contains $y$ and $v$ contains $z$, they are independent, so the general solution is $\phi(x^2 - y^2,\, x^2 - z^2) = 0$, or $x^2 - z^2 = f(x^2 - y^2)$.

## Method of Multipliers and mixed cases

When no pair separates two variables, the **Method of Multipliers** introduces functions $l, m, n$ of $x, y, z$ using equal ratios:

$$
\frac{dx}{P} = \frac{dy}{Q} = \frac{dz}{R} = \frac{l\,dx + m\,dy + n\,dz}{lP + mQ + nR}
$$

Two cases occur in exams:

- **Zero-denominator multipliers:** Choosing $l, m, n$ such that $lP + mQ + nR = 0$ forces $l\,dx + m\,dy + n\,dz = 0$, which integrates when exact.
- **Mixed grouping-and-multiplier cases:** Grouping provides $u = c_1$, and a multiplier fraction with nonzero denominator $lP + mQ + nR$ is equated to an original ratio to find $v = c_2$.

### Worked example: solving by multipliers

Solve $(y - z)p + (z - x)q = x - y$. The auxiliary equations are $\frac{dx}{y - z} = \frac{dy}{z - x} = \frac{dz}{x - y}$.

**Step 1.** With multipliers $(1, 1, 1)$, $(y - z) + (z - x) + (x - y) = 0$, so $dx + dy + dz = 0$ and $u = x + y + z = c_1$.

**Step 2.** With multipliers $(x, y, z)$, $x(y - z) + y(z - x) + z(x - y) = 0$, so $x\,dx + y\,dy + z\,dz = 0$ and $v = x^2 + y^2 + z^2 = c_2$. The general solution is $\phi(x + y + z,\, x^2 + y^2 + z^2) = 0$.

### Worked example: mixed grouping and multipliers

Solve $x^2 p + y^2 q = (x + y)z$. From $\frac{dx}{x^2} = \frac{dy}{y^2} = \frac{dz}{(x + y)z}$, grouping the first two ratios gives $\frac{1}{y} - \frac{1}{x} = c_1$. Next, applying multipliers $(1, -1, 0)$ and equating to the third ratio gives:

$$
\frac{dx - dy}{x^2 - y^2} = \frac{dz}{(x + y)z} \implies \frac{dx - dy}{x - y} = \frac{dz}{z}
$$

Integrating yields $\ln|x - y| = \ln|z| + \ln c_2$, so $v = \frac{x - y}{z} = c_2$ and $\phi\!\left(\frac{1}{y} - \frac{1}{x},\, \frac{x - y}{z}\right) = 0$.

:::caution[Common mistake]
Choosing multipliers that yield **dependent** integrals, such as $u = x + y + z$ and $v = 2x + 2y + 2z$, or forgetting to combine $u = c_1$ and $v = c_2$ into $\phi(u, v) = 0$. Always verify that $u$ and $v$ are independent.
:::

For second-order linear PDEs, see [Homogeneous Linear PDEs of Second Order (CF and PI)](../homogeneous-linear-pdes/) and [Non-Homogeneous Linear PDEs of Second Order (CF and PI)](../non-homogeneous-linear-pdes/).
