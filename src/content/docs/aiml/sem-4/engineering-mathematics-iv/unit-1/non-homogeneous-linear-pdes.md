---
title: "Non-Homogeneous Linear PDEs of Second Order (CF and PI)"
description: "Solving second-order non-homogeneous linear PDEs with constant coefficients using Complementary Function and Particular Integral methods."
---

In [Homogeneous Linear PDEs of Second Order (CF and PI)](../homogeneous-linear-pdes/), every derivative term has the same total order. Physical models such as damped waves or forced heat flow mix lower-order derivatives with second-order terms, yielding a **non-homogeneous linear PDE** with constant coefficients. (First-order equations belong to [Definition, Classification, and Formation of PDEs](../definition-and-formation-of-pdes/) and [Solutions of First-Order Linear PDEs (Lagrange's Method)](../first-order-linear-pdes-lagrange/).)

:::note[Definition]
A constant-coefficient linear PDE $F(D,D')z = \phi(x,y)$, where $z = z(x,y)$, $D = \partial/\partial x$, and $D' = \partial/\partial y$, is **non-homogeneous** when $F(D,D')$ contains derivative terms of unequal total orders. Its complete solution is $z = \text{CF} + \text{PI}$.
:::

## Finding the complementary function

To find the Complementary Function ($\text{CF}$), solve $F(D,D')z = 0$ according to whether $F(D,D')$ factors into linear operators.

| Operator type | Condition on $F(D,D')$ | Method | General form of $\text{CF}$ |
|---|---|---|---|
| Reducible | Factors into $(D-mD'-c)$ terms | Solve each factor and sum | $\sum e^{cx}f_i(y+mx)$ |
| Irreducible | No linear factorization exists | Trial solution $z=Ae^{hx+ky}$ | $\sum Ae^{hx+ky}$ with $F(h,k)=0$ |

### Reducible linear factors

Suppose $F(D,D')$ factors into $(D-m_1D'-c_1)(D-m_2D'-c_2)z = 0$. Each factor $(D-mD'-c)z = 0$ means $p-mq = cz$. Lagrange's auxiliary equations $dx/1 = dy/(-m) = dz/(cz)$ give $y+mx = a$ and $ze^{-cx} = b$, so $z = e^{cx}f(y+mx)$. A repeated factor $(D-mD'-c)^2$ yields $e^{cx}[f_1(y+mx) + x f_2(y+mx)]$, while $(D'-c)z = 0$ gives $e^{cy}f(x)$.

### Irreducible operators

When $F(D,D')$ cannot factor linearly—such as $D^2-D'-1$—substitute $z = Ae^{hx+ky}$ ($A\neq 0$). Since $D$ multiplies by $h$ and $D'$ by $k$, $F(D,D')z = 0$ reduces to $F(h,k) = 0$. Superposing all pairs $(h,k)$ satisfying $F(h,k) = 0$ gives $\text{CF} = \sum Ae^{hx+ky}$.

## Evaluating the particular integral

The Particular Integral is $\text{PI} = \frac{1}{F(D,D')}\phi(x,y)$, evaluated by four rules.

- **Exponential $e^{ax+by}$:** Replacing $D$ by $a$ and $D'$ by $b$ yields $\frac{e^{ax+by}}{F(a,b)}$ when $F(a,b)\neq 0$; if $F(a,b)=0$, write $e^{ax+by}\cdot 1$ and apply the exponential shift rule below.
- **Trigonometric $\sin(ax+by)$ or $\cos(ax+by)$:** Replacing $D^2,DD',D'^2$ by $-a^2,-ab,-b^2$ leaves a linear denominator $\alpha D+\beta D'+\gamma$, which you rationalize with $\alpha D+\beta D'-\gamma$ before substituting second-order terms again.
- **Polynomial $x^r y^s$:** Factor out a non-zero constant $c_0$ to write $F(D,D') = c_0[1+g(D,D')]$, expand $[1+g(D,D')]^{-1} = 1-g+g^2-g^3+\dots$, and discard powers above $D^r$ or $D'^s$.
- **Exponential shift $e^{ax+by}V(x,y)$:** Pulling $e^{ax+by}$ outside shifts both operators: $\frac{1}{F(D,D')}[e^{ax+by}V(x,y)] = e^{ax+by}\frac{1}{F(D+a,D'+b)}V(x,y)$.

## Worked examples

Adding $\text{CF}$ and $\text{PI}$ yields the complete solution $z = \text{CF} + \text{PI}$ for both operator types below.

### Example 1: Reducible operator with exponential and trigonometric terms

Solve $(D^2 - D'^2 + D - D')z = e^{x+2y} + \sin(2x+y)$.

**Step 1 (CF):** Factor the operator as $(D-D')(D+D'+1)$. Matching $(D-mD'-c)$ gives $\text{CF} = f_1(y+x) + e^{-x}f_2(y-x)$.

**Step 2 (PI for $e^{x+2y}$):** Substituting $D=1, D'=2$ gives $F(1,2) = 1-4+1-2 = -4$, so $\text{PI}_1 = -\frac{1}{4}e^{x+2y}$.

**Step 3 (PI for $\sin(2x+y)$):** With $a=2, b=1$, substitute $D^2=-4$ and $D'^2=-1$:

$$
\text{PI}_2 = \frac{1}{-4-(-1)+D-D'}\sin(2x+y) = \frac{D-D'+3}{(D-D')^2-9}\sin(2x+y)
$$

In $(D-D')^2-9 = D^2-2DD'+D'^2-9$, substituting $D^2=-4$, $DD'=-2$, and $D'^2=-1$ gives $-10$. Applying $D-D'+3$ to $\sin(2x+y)$ yields $\cos(2x+y)+3\sin(2x+y)$, so $\text{PI}_2 = -\frac{1}{10}[\cos(2x+y)+3\sin(2x+y)]$. Thus $z = f_1(y+x) + e^{-x}f_2(y-x) - \frac{1}{4}e^{x+2y} - \frac{1}{10}[\cos(2x+y)+3\sin(2x+y)]$.

### Example 2: Irreducible operator with exponential shift

Solve $(D^2 - D' - 1)z = xy e^{x+y}$.

**Step 1 (CF):** Substituting $z = Ae^{hx+ky}$ into $(D^2-D'-1)z = 0$ gives $h^2-k-1 = 0$, so $k = h^2-1$ and $\text{CF} = \sum Ae^{hx+(h^2-1)y}$.

**Step 2 (PI):** Apply the exponential shift rule with $a=1, b=1$:

$$
\text{PI} = e^{x+y}\frac{1}{(D+1)^2-(D'+1)-1}(xy) = -e^{x+y}\frac{1}{1-(2D-D'+D^2)}(xy)
$$

With $g = 2D-D'+D^2$, expanding $(1-g)^{-1} = 1+g+g^2+\dots$ up to $DD'$ gives $(1+g+g^2)(xy) = xy + (2y-x) + (-2-2) = xy+2y-x-4$. Therefore $z = \sum Ae^{hx+(h^2-1)y} + e^{x+y}(x-2y-xy+4)$.

:::caution[Common mistake]
When finding $\text{PI}$ for $\sin(ax+by)$ or $\cos(ax+by)$, never substitute $D=a$ or $D'=b$ into first-order terms. Only second-order terms ($D^2,DD',D'^2$) map to $(-a^2,-ab,-b^2)$; remaining linear terms must be rationalized with the conjugate operator.
:::
