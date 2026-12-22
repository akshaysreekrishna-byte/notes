---
title: "Definition, Classification, and Formation of PDEs"
description: "What partial differential equations are, how first-order PDEs are classified, their solution types, and how they are formed by eliminating constants or arbitrary functions."
---

Physical quantities such as temperature across a plate or displacement on a membrane vary with more than one independent variable, so describing their rates of change requires partial derivatives. Taking $z = z(x, y)$ as the dependent variable and $x, y$ as independent variables, the standard first- and second-order notations are

$$
p = \frac{\partial z}{\partial x}, \quad q = \frac{\partial z}{\partial y}, \quad r = \frac{\partial^2 z}{\partial x^2}, \quad s = \frac{\partial^2 z}{\partial x \partial y}, \quad t = \frac{\partial^2 z}{\partial y^2}
$$

:::note[Definition]
A **partial differential equation (PDE)** is an equation relating an unknown function of two or more independent variables to one or more of its partial derivatives.
:::

## Order and degree

Order and degree categorize a PDE and dictate which solution method applies. The **order** is the order of the highest-order partial derivative in the equation. The **degree** is the highest exponent of that highest-order derivative after clearing all radicals and fractional powers affecting any partial derivative.

In $(r)^2 + xs + yp^3 = 0$, the highest-order derivatives are $r$ and $s$ (second-order), and $r$ carries exponent $2$, so the order is $2$ and the degree is $2$; the $p^3$ term does not affect the degree because $p$ is first-order. In $\sqrt{1 + p^2} = q$, squaring both sides removes the radical to give $1 + p^2 = q^2$, so the equation has order $1$ and degree $2$.

## Classification of first-order PDEs

A general first-order PDE has the form $F(x, y, z, p, q) = 0$. Classifying it by how $z, p, q$ enter shows which solution method works: quasi-linear equations use [Lagrange's method](../first-order-linear-pdes-lagrange/), whereas second-order constant-coefficient equations belong to [homogeneous linear PDEs](../homogeneous-linear-pdes/) and [non-homogeneous linear PDEs](../non-homogeneous-linear-pdes/).

| Class | Standard form | Coefficients of $p, q$ | Example |
|---|---|---|---|
| Linear | $P(x,y)p + Q(x,y)q = R_1(x,y)z + R_2(x,y)$ | Functions of $x, y$ only; $z, p, q$ first-degree | $xp + yq = 3z + x^2$ |
| Semi-linear | $P(x,y)p + Q(x,y)q = R(x,y,z)$ | Functions of $x, y$ only; $z$ may be non-linear | $xp + yq = z^2$ |
| Quasi-linear | $P(x,y,z)p + Q(x,y,z)q = R(x,y,z)$ | Linear in $p, q$; coefficients may involve $z$ | $xzp + yzq = xy$ |
| Non-linear | $F(x,y,z,p,q) = 0$ | Non-linear in $p$ or $q$ ($p^2, pq, \sin p$) | $p^2 + q^2 = 1$ |

## Types of solutions

A first-order PDE in $x$ and $y$ admits three kinds of solutions depending on whether free constants, an arbitrary function, or no parameters remain.

- **Complete integral:** A relation $g(x, y, z, a, b) = 0$ with two independent arbitrary constants $a$ and $b$ (matching the two independent variables) that satisfies the PDE identically.
- **General integral:** A solution with one arbitrary function $\phi$, obtained by setting $b = \phi(a)$ in the complete integral and eliminating $a$ between $g(x, y, z, a, \phi(a)) = 0$ and $\frac{\partial g}{\partial a} = 0$.
- **Singular integral:** An envelope solution with no arbitrary constants, found by eliminating $a$ and $b$ simultaneously from $g = 0$, $\frac{\partial g}{\partial a} = 0$, and $\frac{\partial g}{\partial b} = 0$, provided it satisfies the PDE and is not a special-case choice of $a$ and $b$ in the complete integral.

## Formation by eliminating arbitrary constants

Differentiating $g(x, y, z, a, b) = 0$ once with respect to $x$ and once with respect to $y$ yields two equations involving $p$ and $q$. Together with $g = 0$, these three equations eliminate $a$ and $b$ to give a first-order PDE. If more arbitrary constants than independent variables are present, second-order derivatives ($r, s, t$) are required, producing a higher-order PDE.

### Worked example: eliminating two constants

Form the PDE by eliminating $a$ and $b$ from $z = (x - a)^2 + (y - b)^2$.

**Step 1.** Differentiate with respect to $x$ ($y$ constant):

$$
p = 2(x - a) \implies x - a = \frac{p}{2}
$$

**Step 2.** Differentiate with respect to $y$ ($x$ constant):

$$
q = 2(y - b) \implies y - b = \frac{q}{2}
$$

**Step 3.** Substitute $(x - a)$ and $(y - b)$ into the given equation:

$$
z = \left(\frac{p}{2}\right)^2 + \left(\frac{q}{2}\right)^2 \implies 4z = p^2 + q^2
$$

## Formation by eliminating arbitrary functions

When an equation contains one arbitrary function $\phi(u)$ of a known expression $u(x, y, z)$, differentiating partially with respect to $x$ and $y$ introduces $\phi'(u)$ in both $p$ and $q$ via the chain rule. Eliminating $\phi'(u)$ between those two derivative equations produces a first-order PDE.

### Worked example: eliminating an arbitrary function

Form the PDE by eliminating $\phi$ from $z = y^2 + 2\phi\left(\frac{1}{x} + \ln y\right)$.

**Step 1.** Let $u = \frac{1}{x} + \ln y$ and differentiate partially with respect to $x$:

$$
p = 2\phi'(u)\left(-\frac{1}{x^2}\right) \implies -x^2 p = 2\phi'(u)
$$

**Step 2.** Differentiate partially with respect to $y$:

$$
q = 2y + 2\phi'(u)\left(\frac{1}{y}\right) \implies yq - 2y^2 = 2\phi'(u)
$$

**Step 3.** Equate both expressions for $2\phi'(u)$ to eliminate $\phi'(u)$:

$$
-x^2 p = yq - 2y^2 \implies x^2 p + yq = 2y^2
$$

:::caution[Common mistake]
Students lose marks by stating the degree before clearing radicals on derivatives (for instance, calling $\sqrt{1 + p^2} = q$ degree $1$ instead of $2$), and by forgetting the chain rule on $\phi(u)$ or leaving $a$, $b$, or $\phi'(u)$ uneliminated in the final PDE.
:::
