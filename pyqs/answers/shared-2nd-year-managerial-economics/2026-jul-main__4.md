**Meaning of production.** Production is the process of converting physical inputs into physical output over a specific time period. Engineers and managers study how input combinations determine output so they can choose plant locations, staff sizes, and technology levels without wasting scarce resources. Five core factors enter industrial production: **land** ($N$), **labour** ($L$), **capital** ($K$), **machinery** ($M$), and **raw materials** ($R$). Depending on the stages and outputs involved, industrial production takes three forms:

1. **Single-output production:** Output is obtained directly from raw materials in one stage, such as mud bricks from mud and water, cement bricks from cement and water, or salt extraction.
2. **Processing production:** A raw material passes sequentially through multiple stages using specialised machinery, such as manufacturing a duster across four stages or assembling a mobile phone across many stages.
3. **Multi-production (multi-processing):** One raw material yields a primary product alongside commercial byproducts, such as refining crude oil into petrol, diesel, kerosene, lubricants, wax, tar, white petrol, and aviation fuel.

Raw material characteristics also guide plant location: factories using localized, weight-losing materials (such as iron ore) locate near mines to avoid freight on waste mass, whereas ubiquitous materials (such as sand and water) and pure materials allow market-oriented locations.

**Production function.** A **production function** expresses the technical relationship between the quantities of physical inputs employed and the maximum physical output obtained during a given time period under existing technology. In general form, output $Q$ is written across all inputs or simplified to labour and capital:

$$
Q = f(L, K, N, M, R) \qquad \text{or} \qquad Q = f(L, K)
$$

Every production function has four defining characteristics: it applies to a **particular time period**, depends on the **technical approach** (existing technology), relates **physical inputs to physical output** rather than monetary costs, and combines **divisible inputs** (labour hours, materials) with **indivisible inputs** (heavy machines). Economists classify production functions by time horizon into short-run and long-run functions.

**1. Short-run production function (Law of Variable Proportions).** In the short run, machinery and plant capacity remain fixed while management varies labour ($L$). Output is tracked using Total Product ($TP$), Average Product ($AP = TP / L$), and Marginal Product ($MP_n = TP_n - TP_{n-1}$). The Law of Variable Proportions states that as successive units of a variable factor are added to fixed factors, marginal product first rises, then diminishes, and eventually turns negative across three stages:

| Labour ($L$) | Total Product ($TP$) | Average Product ($AP$) | Marginal Product ($MP$) | Stage |
|---|---|---|---|---|
| $1$ | $8$ | $8.0$ | $8$ | Stage I: $AP$ rises, $MP$ rises |
| $2$ | $20$ | $10.0$ | $12$ | Stage I: $AP$ rises, $MP$ rises |
| $3$ | $36$ | $12.0$ | $16$ | Stage I: $MP$ peaks |
| $4$ | $48$ | $12.0$ | $12$ | Boundary I/II: $AP = MP$ (max $AP$) |
| $5$ | $55$ | $11.0$ | $7$ | Stage II: $TP$ rises, $AP$ and $MP$ fall |
| $6$ | $60$ | $10.0$ | $5$ | Stage II: diminishing returns |
| $7$ | $60$ | $8.57$ | $0$ | Boundary II/III: max $TP$, $MP = 0$ |
| $8$ | $56$ | $7.0$ | $-4$ | Stage III: $TP$ falls, $MP$ negative |

![Three stages of the Law of Variable Proportions showing TP, AP, and MP curves](@img/shared-2nd-year-managerial-economics/2026-jul-main__4-law-of-variable-proportions.jpg)

In **Stage I** ($L = 1$ to $4$), underutilized fixed capital allows specialization, pushing $AP$ to its maximum where $AP = MP$. In **Stage II** ($L = 4$ to $7$), $MP$ falls from $12$ to $0$ while $TP$ reaches its maximum of $60$ units; this is the **rational zone of operation**. In **Stage III** ($L > 7$), overcrowding makes $MP$ negative ($-4$) and lowers $TP$, so rational firms avoid it.

**2. Long-run production functions (Returns to Scale and Cobb-Douglas).** In the long run, all inputs vary together. Firms evaluate least-cost input mixes using **isoquants** (equal-product curves showing combinations of $L$ and $K$ for a fixed output, with slope $MRTS_{LK} = MP_L / MP_K$) and measure **returns to scale**. A **linear homogeneous production function** of degree one satisfies:

$$
mP = F(mx, my)
$$

Scaling both inputs $(x, y)$ by a positive factor $m$ scales output $P$ by the exact same factor $m$, giving **constant returns to scale** (whereas output growing faster than $m$ indicates increasing returns, and slower than $m$ indicates decreasing returns).

Paul H. Douglas and C. W. Cobb formulated the classic empirical manufacturing production function using capital ($C$) and labour ($L$), with positive technology constant $A$ and output elasticity $\alpha$ ($0 < \alpha < 1$):

$$
P = A C^\alpha L^{1-\alpha}
$$

Because the exponents sum to $\alpha + (1 - \alpha) = 1$, this Cobb-Douglas function is linear homogeneous and exhibits constant returns to scale.

**Worked example.** Suppose a factory follows $P = 10 C^{0.4} L^{0.6}$ with $C = 32$ machine units and $L = 32$ workers. Initial output is:

$$
P_1 = 10 (32)^{0.4} (32)^{0.6} = 10 (32)^{1} = 320\text{ units}
$$

Doubling both inputs to $C' = 64$ and $L' = 64$ yields:

$$
P_2 = 10 (64)^{0.4} (64)^{0.6} = 10 (64)^{1} = 640\text{ units}
$$

Doubling all inputs doubles output from $320$ to $640$ units, verifying constant returns to scale.

**Conclusion.** Production converts physical inputs into goods under technical constraints captured by the production function. Managers apply the short-run Law of Variable Proportions to operate inside Stage II with fixed plant capacity, and use long-run linear homogeneous and Cobb-Douglas functions to plan plant expansion and returns to scale.
