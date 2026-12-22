---
title: "Heat Diffusion and Vibration Problems"
description: "Physical derivation of the one-dimensional wave and heat diffusion equations, including steady-state behavior."
---

Conservation laws translate physical systems into partial differential equations (PDEs). Coupled with [Initial and Boundary Conditions](../initial-and-boundary-conditions/), force balance on a string yields the wave equation, while energy balance in a bar yields the heat diffusion equation.

## Transverse vibrations of a taut string

Consider a flexible, homogeneous string of linear mass density $\rho$ under large constant tension $T$, with gravity neglected. For small planar vertical displacements $u(x, t)$ and small slopes ($|u_x| \ll 1$), $\sin\theta \approx u_x$. On an element of length $\Delta x$, Newton's second law balances mass times acceleration against the net vertical tension force: $\rho \Delta x \, u_{tt} = T \, \Delta u_x$. Dividing by $\rho \Delta x$ and letting $\Delta x \to 0$ gives the 1D wave equation:

$$
u_{tt} = c^2 u_{xx}, \qquad c^2 = \frac{T}{\rho}
$$

Here $c$ is the wave speed. A steel wire with $\rho = 0.01\text{ kg/m}$ and $T = 100\text{ N}$ has $c^2 = 10{,}000\text{ m}^2/\text{s}^2$, so waves travel at $c = 100\text{ m/s}$. Solution methods appear in [D'Alembert's Solution of the Wave Equation](../dalemberts-solution-wave-equation/) and [Separation of Variables in Cartesian Coordinates](../separation-of-variables-cartesian/).

## One-dimensional heat diffusion and steady state

Consider a uniform bar of cross-sectional area $A$, density $\rho$, specific heat $s$, and thermal conductivity $k$, insulated laterally so heat flows only along $x$. By Fourier's law, heat flux is $-k u_x$. Equating stored thermal energy rate in a slice $\Delta x$ to net heat inflow gives $\rho s A \Delta x \, u_t = k A \, \Delta u_x$. Dividing by $\rho s A \Delta x$ as $\Delta x \to 0$ yields the 1D heat equation:

$$
u_t = c^2 u_{xx}, \qquad c^2 = \alpha = \frac{k}{\rho s}
$$

Here $c^2$ (also written $\alpha$) is **thermal diffusivity**. When temperature varies with time ($u_t \neq 0$), diffusion is **transient** (solved in [One-Dimensional Diffusion Equation by Separation of Variables](../one-dimensional-diffusion-equation/)). At **steady state** ($u_t = 0$), the PDE reduces to $u_{xx} = 0$, giving a linear temperature profile $u(x) = a x + b$.
