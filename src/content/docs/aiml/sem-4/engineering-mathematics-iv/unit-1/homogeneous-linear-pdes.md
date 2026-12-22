---
title: "Homogeneous Linear PDEs of Second Order (CF and PI)"
description: "How to solve second-order homogeneous linear PDEs with constant coefficients using the complementary function and particular integral."
---

A second-order partial differential equation (PDE) with constant coefficients is **homogeneous** when every derivative term has total order two. Unlike [first-order PDEs](../definition-and-formation-of-pdes/), [Lagrange's method](../first-order-linear-pdes-lagrange/), or [non-homogeneous linear PDEs](../non-homogeneous-linear-pdes/), a homogeneous second-order equation takes the form $a_0 r + a_1 s + a_2 t = \phi(x, y)$, where $r = \partial^2 z/\partial x^2$, $s = \partial^2 z/(\partial x\partial y)$, and $t = \partial^2 z/\partial y^2$. Writing $D = \partial/\partial x$ and $D' = \partial/\partial y$ turns differentiation into algebra and splits the solution into the **Complementary Function (CF)** and the **Particular Integral (PI)**.

:::note[Definition]
A **homogeneous linear PDE of second order with constant coefficients** has the form $F(D, D')z = (a_0 D^2 + a_1 DD' + a_2 D'^2)z = \phi(x, y)$. Its complete solution is $z = \text{CF} + \text{PI}$, where $\text{CF}$ solves $F(D, D')z = 0$ and $\text{PI} = \frac{1}{F(D, D')}\phi(x, y)$.
:::

## Auxiliary equation and Complementary Function

Testing $z = f(y + mx)$ gives $Dz = mf'$ and $D'z = f'$, so $(D - mD')z = 0$. Factoring $F(D, D')$ therefore reduces to solving the **auxiliary equation** $F(m, 1) = a_0 m^2 + a_1 m + a_2 = 0$ ($D = m, D' = 1$) for roots $m_1, m_2$.

- **Distinct real roots ($m_1 \neq m_2$):** Each factor acts independently, giving $\text{CF} = f_1(y + m_1 x) + f_2(y + m_2 x)$ for arbitrary functions $f_1, f_2$.
- **Repeated real roots ($m_1 = m_2 = m$):** Solving $(D - mD')^2 z = 0$ in two stages multiplies the second term by $x$, giving $\text{CF} = f_1(y + mx) + x f_2(y + mx)$.
- **Complex conjugate roots ($m = \alpha \pm i\beta$):** Using the distinct-roots formula gives $\text{CF} = f_1(y + (\alpha + i\beta)x) + f_2(y + (\alpha - i\beta)x)$.

When $a_0 = 0$, $F(D, D')$ contains a factor $D'$, whose solution $D'z = 0$ contributes $f_1(x)$.

## Rules for the Particular Integral

Treating $\frac{1}{F(D, D')}$ as the inverse operator evaluates $\text{PI}$ from the form of $\phi(x, y)$. Differentiating $e^{ax+by}$ replaces $(D, D')$ by $(a, b)$, while differentiating $\sin(ax+by)$ or $\cos(ax+by)$ twice replaces $D^2 \to -a^2$, $DD' \to -ab$, and $D'^2 \to -b^2$.

| Form of $\phi(x, y)$ | Rule for $\frac{1}{F(D, D')}\phi(x, y)$ | Condition |
|---|---|---|
| $e^{ax+by}$ | $\frac{e^{ax+by}}{F(a, b)}$ | $F(a, b) \neq 0$ |
| $\sin(ax+by)$ or $\cos(ax+by)$ | Replace $D^2 \to -a^2$, $DD' \to -ab$, $D'^2 \to -b^2$ | Denominator $\neq 0$ |
| $x^r y^s$ | Factor out $D^2$ (or $D'^2$) and expand in $D'/D$ | Truncate above $y^s$ (or $x^r$) |
| General $\phi(ax+by)$ | $\frac{1}{F(a, b)}\iint \phi(u)\,du\,du$ with $u = ax + by$ | $F(a, b) \neq 0$ |

When $F(a, b) = 0$, the denominator vanishes (**failure case**), so $(bD - aD')$ divides $F(D, D')$. Evaluate any non-failing factor first, then clear each repeated critical factor via $\frac{1}{(bD - aD')^k}\psi(ax+by) = \frac{x^k}{k!\,b^k}\psi(ax+by)$ for $b \neq 0$ (if $b = 0$, integrate $k$ times in $x$). For $e^{ax+by}$, equivalently use $\text{PI} = x\frac{1}{\partial F/\partial D}e^{ax+by}$ at $(a, b)$.

## Worked examples

Find $\text{CF}$ from $F(m, 1) = 0$, evaluate $\text{PI}$ term by term, and combine $z = \text{CF} + \text{PI}$.

### Example 1: distinct roots with exponential and failure-case sine

Solve $(D^2 - 3DD' + 2D'^2)z = e^{2x+3y} + \sin(x+y)$.

**Step 1 (CF):** The auxiliary equation $m^2 - 3m + 2 = (m - 1)(m - 2) = 0$ gives $m_1 = 1, m_2 = 2$, so $\text{CF} = f_1(y + x) + f_2(y + 2x)$.

**Step 2 ($\text{PI}_1$):** With $a = 2, b = 3$, $F(2, 3) = 4 - 18 + 18 = 4 \neq 0$, so $\text{PI}_1 = \frac{1}{4}e^{2x+3y}$.

**Step 3 ($\text{PI}_2$):** Substituting $D^2 \to -1, DD' \to -1, D'^2 \to -1$ yields $-1 + 3 - 2 = 0$ (failure case). Factor into $(D - D')(D - 2D')$ and multiply by $(D + 2D')$:

$$\frac{1}{D - 2D'}\sin(x+y) = \frac{D + 2D'}{D^2 - 4D'^2}\sin(x+y) = \frac{\cos(x+y) + 2\cos(x+y)}{-1 + 4} = \cos(x+y)$$

Applying the failure rule ($a = b = k = 1$) gives $\text{PI}_2 = \frac{1}{D - D'}\cos(x+y) = x\cos(x+y)$.

**Complete solution:** $z = f_1(y + x) + f_2(y + 2x) + \frac{1}{4}e^{2x+3y} + x\cos(x+y)$.

### Example 2: repeated roots with a polynomial term

Solve $(D^2 - 2DD' + D'^2)z = 12xy$.

**Step 1 (CF):** The auxiliary equation $(m - 1)^2 = 0$ gives repeated roots $m = 1, 1$, so $\text{CF} = f_1(y + x) + x f_2(y + x)$.

**Step 2 (PI):** Factor out $D^2$ and expand $(1 - D'/D)^{-2}$ up to $D'/D$, since $D'^2(12xy) = 0$:

$$\text{PI} = \frac{1}{D^2}\left(1 + \frac{2D'}{D}\right)(12xy) = \frac{1}{D^2}\left(12xy + \frac{24x}{D}\right) = \frac{1}{D^2}(12xy + 12x^2) = 2x^3y + x^4$$

**Complete solution:** $z = f_1(y + x) + x f_2(y + x) + 2x^3y + x^4$.

:::caution[Common mistake]
Replacing $D^2$ by $+a^2$ instead of $-a^2$ for $\sin(ax+by)$ or $\cos(ax+by)$, or substituting $(a, b)$ into a linear factor $(D - mD')$ without multiplying by $(D + mD')$, causes frequent sign and coefficient errors.
:::
