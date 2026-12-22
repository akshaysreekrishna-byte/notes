---
title: "Initial and Boundary Conditions"
description: "Distinguishing initial and boundary conditions, Dirichlet, Neumann, and Robin types, and homogeneous vs. non-homogeneous physical meanings."
---

A partial differential equation has infinitely many solutions; to single out a unique physical solution (see [Classification of Second-Order Linear PDEs](../classification-of-second-order-pdes/)), we supply auxiliary conditions. **Initial conditions (ICs)** fix the state across the spatial domain at $t = 0$. For a string or rod of length $L$ (see [Heat Diffusion and Vibration Problems](../heat-diffusion-and-vibration-problems/)), an IC gives the initial temperature $u(x, 0) = f(x)$, or both the initial displacement $u(x, 0) = f(x)$ and initial velocity $u_t(x, 0) = g(x)$ when the PDE is second-order in time. **Boundary conditions (BCs)** constrain $u$ or its derivatives at spatial boundaries like $x = 0$ and $x = L$ for $t > 0$.

## Types of boundary conditions

At a boundary with outward normal derivative $u_n$ (equal to $\pm u_x$ at one-dimensional ends), conditions take three forms.

- **Dirichlet condition:** the value of $u$ is prescribed, modeling a fixed string end $u(0, t) = 0$ or a rod end at constant temperature $u(0, t) = T_1$.
- **Neumann condition:** the normal derivative $u_n$ is prescribed, modeling a free string end or an insulated rod end with zero flux, $u_x(L, t) = 0$.
- **Robin (mixed) condition:** a linear combination $\alpha u + \beta u_n = \gamma$ (constants $\alpha, \beta$ not both zero) links value and flux, modeling convective cooling.

## Homogeneous vs. non-homogeneous conditions

A condition is **homogeneous** when its right-hand side is zero ($u(0, t) = 0$ or $u_x(L, t) = 0$) and **non-homogeneous** when it is non-zero ($u(L, t) = T_2$). For instance, a rod of length $L$ with initial temperature $u(x, 0) = 50\sin(\pi x / L)$, an ice-cooled end $u(0, t) = 0$ (homogeneous Dirichlet), and an insulated end $u_x(L, t) = 0$ (homogeneous Neumann) yields one unique temperature distribution $u(x, t)$.
