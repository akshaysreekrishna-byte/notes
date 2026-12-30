---
title: "PYQs: Unit 3: Theory of Production, Cost, Break-Even Analysis, and Markets (CSE)"
---

Questions are grouped by marks. Click a question to see its answer.

## Frequently asked

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · <span class="pyq-badge hot">Asked 2 times</span> Jun/Jul 2026, Main (Civil, Mech, CSE), May 2026, Class Test-II (CSE)

What do you mean by breakeven analysis?

</summary>

**Break-even analysis** is a cost-volume-profit technique used to determine the **Break-Even Point (BEP)**, the output or sales level at which total revenue equals total expenditure ($\text{Revenue} = \text{Expenditure}$), leaving no profit and no loss ($P = 0$). In plain words, it tells managers the minimum sales needed to cover all fixed costs ($FC$) and variable costs before profit begins, given by $\text{BEP (units)} = \frac{FC}{C/u}$ where $C/u$ is contribution per unit.

</details>

## Long answer (8 or more marks)

<details>
<summary>

**Q4** · <span class="pyq-badge long">12 marks</span> · Jun/Jul 2026, Main (Civil, Mech, CSE)

What do you mean by production? Explain the production functions.

</summary>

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

![Three stages of the Law of Variable Proportions showing TP, AP, and MP curves](../../../../../../assets/pyq-images/shared-2nd-year-managerial-economics/2026-jul-main__4-law-of-variable-proportions.jpg)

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

</details>

<details>
<summary>

**Q5** · <span class="pyq-badge long">12 marks</span> · Jun/Jul 2026, Main (Civil, Mech, CSE)

Explain different types of markets. How price will be determined under perfect competition?

</summary>

**Meaning of a market.** A market is any setting where buyers and sellers interact to exchange goods or services and establish a price. Market structure depends on the number of sellers, product differentiation, entry barriers, and the degree of control firms hold over price.

**Types of markets.** Economists classify markets into four primary structures based on competition intensity and pricing power:

1. **Perfect Competition:** A market with very many buyers and sellers trading a homogeneous (identical) product at one uniform price set by industry demand and supply. There are no entry or exit barriers, and every individual firm acts as a **price-taker**.
2. **Monopoly:** A market where a single producer controls a unique product that has no close substitutes across many buyers, protected by high technical or legal entry barriers (for example, Indian Railways or historically state-run NTPC, ONGC, and Air India). The monopolist is a **price-maker** facing a downward-sloping demand curve. Because unchecked monopolies can inflate prices, create artificial shortages, or lower quality, governments often regulate them or undertake **nationalization**.
3. **Monopolistic Competition:** A market with many sellers offering differentiated products that are close but imperfect substitutes (for example, branded soaps or garments). Entry barriers are low, and product differentiation through branding and advertising gives each firm limited control over its price.
4. **Oligopoly and Duopoly:** A market dominated by a few large sellers (**oligopoly**) or exactly two sellers (**duopoly**) trading either identical or differentiated products behind high entry barriers. Firms act strategically and sometimes form associations to fix prices by mutual consent, as seen in OPEC oil pricing.

| Market structure | Number of sellers | Product type | Entry barriers | Price control |
|---|---|---|---|---|
| Perfect Competition | Very many | Homogeneous | None | Price-taker |
| Monopoly | Single | Unique (no substitutes) | High or legal | Price-maker |
| Monopolistic Competition | Many | Differentiated | Low | Limited |
| Oligopoly / Duopoly | Few / two | Identical or differentiated | High | Strategic / joint |

**Price determination under perfect competition.** Perfect competition rests on nine key features: a large number of buyers and sellers, homogeneous products with equal cost conditions, free entry and exit of firms, free mobility of factors of production, perfect market information for all participants, absence of transport costs (keeping prices uniform across locations), absence of publicity, absence of advertisement, and price-taking behaviour driven by profit maximization.

Because no individual buyer or seller can influence the market total, **industry equilibrium price ($P^*$)** is determined by the intersection of the downward-sloping market demand curve ($DD$) and the upward-sloping market supply curve ($SS$), where quantity demanded equals quantity supplied ($Q_d = Q_s$). If the prevailing price lies above $P^*$, excess supply (surplus) forces sellers to lower prices; if the price lies below $P^*$, excess demand (shortage) bids the price up until $P^*$ is restored.

![Industry demand and supply setting price P* and firm profit-maximizing equilibrium under perfect competition](../../../../../../assets/pyq-images/shared-2nd-year-managerial-economics/2026-jul-main__5-perfect-competition-price-determination.jpg)

Once the industry establishes $P^*$, each individual firm takes $P^*$ as given and faces a horizontal demand curve where Average Revenue equals Marginal Revenue equals Price ($AR = MR = P^*$). To maximize profit, the firm selects output $Q^*$ where marginal revenue equals marginal cost ($MR = MC$) and the $MC$ curve cuts the $MR$ line from below (with $MC$ rising).

In the **short run**, depending on its cost position relative to $P^*$, a competitive firm can earn supernormal profit ($P^* > AC$), earn normal profit ($P^* = AC$), or minimize losses ($P^* \ge AVC$, shutting down only if price falls below average variable cost $AVC$). In the **long run**, free entry and exit eliminate excess profits and losses: supernormal profits attract new firms, shifting industry supply $SS$ rightward and lowering $P^*$, whereas losses push firms out, shifting supply leftward and raising $P^*$. Long-run equilibrium settles where every firm earns only normal profit at the minimum point of its long-run average cost curve:

$$
P^* = AR = MR = MC = \min LAC
$$

**Worked example.** Suppose market price equals marginal cost under competitive pricing with inverse demand $P = 140 - Q$ and total cost $TC = 200 + 20Q + Q^2$, giving $MC = 20 + 2Q$. Equating $P = MC$:

$$
140 - Q_c = 20 + 2Q_c \implies 3Q_c = 120 \implies Q_c = 40\text{ units}
$$

Substituting $Q_c = 40$ gives competitive price $P_c = 140 - 40 = \text{Rs.\ }100$, total revenue $TR = \text{Rs.\ }4{,}000$, total cost $TC = 200 + 800 + 1600 = \text{Rs.\ }2{,}600$, and profit $= \text{Rs.\ }1{,}400$.

**Conclusion.** Market structures differ sharply in seller concentration, product differentiation, and pricing power. Under perfect competition, industry demand and supply jointly determine a uniform price $P^*$, and individual firms adjust output to $P^* = MC$, ensuring only normal profits in the long run.

</details>

<details>
<summary>

**Q3** · <span class="pyq-badge long">10 marks</span> · May 2026, Class Test-II (CSE)

The following information is collected from the records of a company
- Production and Sales - 3000 units
- Selling price per unit - Rs.20
- Material cost per unit - Rs.10
- Labour cost per unit - Rs. 4

Overhead cost per unit is 50 % on labour cost
Total fixed costs – Rs. 6000

Calculate : 1) P/V Ratio 2) BEP in units and volume 3) Margin safety in terms of units and volume

Sales required to earn a profit of Rs.80,000/-

</summary>

Cost-Volume-Profit (CVP) analysis separates total expenditure into fixed and variable components to evaluate profitability, the no-profit no-loss threshold, and target sales volume.

**Given data.** From the company records for the current operating period:

- Production and sales volume ($Q$) = $3{,}000\text{ units}$
- Selling price per unit ($SP$) = $\text{Rs. } 20$
- Material cost per unit = $\text{Rs. } 10$
- Labour cost per unit = $\text{Rs. } 4$
- Variable overhead cost per unit = $50\%$ of labour cost
- Total fixed costs ($FC$) = $\text{Rs. } 6{,}000$

**Step 1: Variable cost, contribution, and marginal income statement.** Summing all unit variable expenses gives total variable cost per unit ($VC/u$). Since overhead is specified as $50\%$ of labour cost, variable overhead equals half of $\text{Rs. } 4$, which is $\text{Rs. } 2$ per unit.

$$VC/u = 10 + 4 + (0.50 \times 4) = 10 + 4 + 2 = \text{Rs. } 16\text{ per unit}$$

Subtracting unit variable cost from unit selling price gives unit contribution ($C/u$), which represents the amount each unit contributes toward recovering fixed costs and generating profit.

$$C/u = SP - VC/u = 20 - 16 = \text{Rs. } 4\text{ per unit}$$

At the current volume of $3{,}000\text{ units}$, the marginal income statement summarizes revenue, variable cost, contribution, and net profit:

| Particulars | Per unit (Rs.) | Total for 3,000 units (Rs.) |
|---|---|---|
| Sales ($S$) | 20 | 60,000 |
| Less: Variable cost ($VC$) | 16 | 48,000 |
| **Contribution ($C = S - VC$)** | **4** | **12,000** |
| Less: Fixed costs ($FC$) | — | 6,000 |
| **Net Profit ($P = C - FC$)** | — | **6,000** |

**Step 2: P/V Ratio.** The Profit-Volume (P/V) ratio measures contribution as a percentage of sales revenue. It remains constant as long as selling price and variable cost per unit do not change.

$$\text{P/V ratio} = \frac{C/u}{SP} \times 100 = \frac{4}{20} \times 100 = 20\%$$

Cross-checking with aggregate totals yields the same value: $\frac{12{,}000}{60{,}000} \times 100 = 20\%$. Thus, every rupee of sales generates $20\text{ paise}$ of contribution.

**1) Final answer: P/V Ratio = 20%**

**Step 3: Break-Even Point (BEP) in units and sales volume.** The Break-Even Point is the activity level where total revenue equals total cost, leaving zero profit and zero loss. Dividing fixed costs by unit contribution yields physical units, whereas dividing by the P/V ratio yields sales volume in Rupees.

$$\text{BEP (units)} = \frac{FC}{C/u} = \frac{6{,}000}{4} = 1{,}500\text{ units}$$

$$\text{BEP (Rs.)} = \frac{FC}{\text{P/V ratio}} = \frac{6{,}000}{20\%} = \frac{6{,}000 \times 100}{20} = \text{Rs. } 30{,}000$$

Verification confirms that selling $1{,}500\text{ units}$ at $\text{Rs. } 20$ generates $\text{Rs. } 30{,}000$, which matches total variable cost ($1{,}500 \times 16 = \text{Rs. } 24{,}000$) plus fixed cost ($\text{Rs. } 6{,}000$).

**2) Final answer: BEP = 1,500 units and Rs. 30,000 in sales volume**

**Step 4: Margin of Safety (MS) in units and sales volume.** The Margin of Safety is the excess of actual sales over break-even sales, indicating how much sales can fall before the firm incurs a loss.

$$\text{MS (units)} = \text{Actual Sales (units)} - \text{BEP (units)} = 3{,}000 - 1{,}500 = 1{,}500\text{ units}$$

$$\text{MS (Rs.)} = \text{Actual Sales (Rs.)} - \text{BEP (Rs.)} = 60{,}000 - 30{,}000 = \text{Rs. } 30{,}000$$

Using profit directly confirms the same result: $\text{MS (Rs.)} = \frac{P}{\text{P/V ratio}} = \frac{6{,}000}{20\%} = \text{Rs. } 30{,}000$, representing a $50\%$ safety buffer relative to current sales.

**3) Final answer: Margin of Safety = 1,500 units and Rs. 30,000 in sales volume**

**Step 5: Sales required to earn a profit of Rs. 80,000.** To achieve a desired profit ($DP$) of $\text{Rs. } 80{,}000$, total contribution must cover both fixed costs and the target profit.

$$S_{\text{target}} = \frac{FC + DP}{\text{P/V ratio}} = \frac{6{,}000 + 80{,}000}{20\%} = \frac{86{,}000 \times 100}{20} = \text{Rs. } 4{,}30{,}000$$

In physical terms, this corresponds to $\frac{86{,}000}{4} = 21{,}500\text{ units}$. At $\text{Rs. } 4{,}30{,}000$ sales, total contribution is $20\% \times 4{,}30{,}000 = \text{Rs. } 86{,}000$, leaving $\text{Rs. } 80{,}000$ profit after deducting $\text{Rs. } 6{,}000$ fixed costs.

**4) Final answer: Required sales = Rs. 4,30,000 (21,500 units)**

**Conclusion.** The company currently operates well inside the profit zone with half of its revenue as safety cushion, though earning $\text{Rs. } 80{,}000$ profit requires expanding sales more than sevenfold under the existing cost structure.

</details>

<details>
<summary>

**Q4(a)** · <span class="pyq-badge long">8 marks</span> · July 2025, Main (Mech, CSE, Mining)

Explain the Iso-Quant production function and the equilibrium of the firm.

</summary>

In the long run, all inputs can be varied together. Firms represent the technical relationship between labour ($L$) and capital ($K$) using the **isoquant production function** $Q = f(L, K)$, and determine the least-cost input combination—**equilibrium of the firm**—by pairing isoquants with an isocost line.

**1. Isoquant production function and MRTS.** An **isoquant** (equal-product curve) is the locus of all technically efficient combinations of labour and capital that yield the same total physical output $Q$. Moving along a single isoquant substitutes one input for the other while keeping output constant ($\Delta Q = 0$), so the gain from extra labour equals the output lost from reduced capital:

$$
MRTS_{LK} = -\frac{\Delta K}{\Delta L} = \frac{MP_L}{MP_K}
$$

Here, the **Marginal Rate of Technical Substitution ($MRTS_{LK}$)** measures the units of capital given up per extra unit of labour added, and $MP_L$, $MP_K$ are the marginal products of labour and capital.

**2. Properties of isoquants.** Standard isoquants exhibit four properties:
- **Downward-sloping:** With positive marginal products, increasing $L$ requires reducing $K$ to hold $Q$ constant.
- **Convex to the origin:** As labour replaces capital, $MP_L$ falls and $MP_K$ rises, so $MRTS_{LK}$ diminishes and the curve flattens rightward.
- **Higher curves represent higher output:** Isoquants farther to the northeast use more inputs and yield greater $Q$.
- **Never intersect:** Crossing isoquants would assign two different output levels to the same $(L, K)$ bundle, violating technical efficiency.

**3. Isocost line.** An **isocost line** shows every $(L, K)$ combination a firm can purchase for a fixed cost outlay $C$ at wage rate $w$ and capital rent $r$:

$$
C = wL + rK \implies K = \frac{C}{r} - \frac{w}{r}L
$$

Its vertical intercept is $C/r$, horizontal intercept is $C/w$, and slope is $-w/r$.

**4. Equilibrium of the firm.** A cost-minimizing firm attains **producer equilibrium** where its target isoquant is tangent to the lowest attainable isocost line, making their slopes equal:

$$
MRTS_{LK} = \frac{MP_L}{MP_K} = \frac{w}{r} \implies \frac{MP_L}{w} = \frac{MP_K}{r}
$$

![Producer equilibrium at tangency E between isoquant IQ2 and isocost line AB](../../../../../../assets/pyq-images/shared-2nd-year-managerial-economics/2025-jul-main__4-a-isoquant-isocost-equilibrium.jpg)

If $MRTS_{LK} > w/r$, then $MP_L/w > MP_K/r$, meaning an extra rupee spent on labour yields more output than on capital, so the firm hires more $L$ and less $K$ until equality holds. Conversely, if $MRTS_{LK} < w/r$, it substitutes capital for labour. Lower isoquants like $IQ_1$ give less output for budget $C$, while higher ones like $IQ_3$ exceed the budget.

**Example.** Suppose a plant faces $w = \text{Rs.\ }200$ and $r = \text{Rs.\ }400$, with $MP_L = 12$ and $MP_K = 16$. Since $MRTS_{LK} = 12/16 = 0.75 > w/r = 200/400 = 0.5$, labour yields $0.06$ units per rupee against $0.04$ for capital. The firm replaces capital with labour until tangency, say at $(L^* = 20, K^* = 10)$, giving minimum cost $C = 200(20) + 400(10) = \text{Rs.\ }8{,}000$.

**Conclusion.** Pairing isoquants with isocost lines identifies the unique tangency point where a firm produces a target output at minimum total cost.

</details>

<details>
<summary>

**Q6** · <span class="pyq-badge long">12 marks</span> · July 2025, Main (Mech, CSE, Mining)

Calculate the P/V ratio, BEP and Margin of Safety from the following details.
- Sales: Rs.4,00,000,
- Fixed cost: Rs. 1,00,000 and
- Variable cost: Rs. 2,90,000

</summary>

Cost-Volume-Profit (CVP) analysis links sales revenue, variable costs, and fixed costs to determine profitability and risk. The three required metrics are the **Profit-Volume (P/V) ratio**, **Break-Even Point (BEP)**, and **Margin of Safety ($MS$)**.

**Given data.**
- Sales ($S$) = Rs. 4,00,000
- Fixed Cost ($FC$) = Rs. 1,00,000
- Variable Cost ($VC$) = Rs. 2,90,000

Because unit selling price and unit variable cost are not provided, the break-even point and margin of safety are computed in sales value (Rupees) rather than physical units.

**Marginal income statement.** Subtracting variable cost from sales yields **Contribution ($C$)**, which first recovers fixed cost and then leaves net **Profit ($P$)**.

| Item | Formula | Amount (Rs.) | Percentage of Sales |
|---|---|---|---|
| Sales ($S$) | Given | 4,00,000 | 100.00% |
| Less: Variable Cost ($VC$) | Given | 2,90,000 | 72.50% |
| **Contribution ($C$)** | $S - VC$ | **1,10,000** | **27.50%** |
| Less: Fixed Cost ($FC$) | Given | 1,00,000 | 25.00% |
| **Profit ($P$)** | $C - FC$ | **10,000** | **2.50%** |

**1. Profit-Volume (P/V) Ratio.** The P/V ratio measures contribution as a percentage of sales, showing how many Rupees of every Rs. 100 of sales remain after variable expenses to cover fixed cost and earn profit.

$$\text{P/V ratio} = \frac{C}{S} \times 100 = \frac{S - VC}{S} \times 100$$

Substituting the given figures:

$$\text{P/V ratio} = \frac{4,00,000 - 2,90,000}{4,00,000} \times 100 = \frac{1,10,000}{4,00,000} \times 100 = 0.275 \times 100 = 27.5\%$$

Every Rs. 100 of sales generates Rs. 27.50 toward fixed cost recovery and profit, while the remaining Rs. 72.50 (72.5%) covers variable cost.

**Final Answer (1): P/V ratio = 27.5%**

**2. Break-Even Point (BEP).** The break-even point is the sales level where total revenue equals total cost ($TR = TC$), leaving no profit and no loss ($P = 0$). Dividing fixed cost by the P/V ratio gives break-even sales in Rupees:

$$\text{BEP (in Rs.)} = \frac{FC}{\text{P/V ratio}} = \frac{FC \times S}{C}$$

Using the exact fraction $27.5\% = \frac{11}{40}$ avoids rounding drift:

$$\text{BEP (in Rs.)} = \frac{1,00,000}{27.5\%} = \frac{1,00,000 \times 100}{27.5} = \frac{40,00,000}{11} = \text{Rs. } 3,63,636.36$$

Verification confirms this result: at sales of Rs. 3,63,636.36, variable cost is $72.5\%$ of Rs. 3,63,636.36, which equals Rs. 2,63,636.36. Adding fixed cost of Rs. 1,00,000 produces total cost of Rs. 3,63,636.36, matching sales revenue with zero profit and zero loss.

**Final Answer (2): Break-Even Point (BEP) = Rs. 3,63,636.36**

**3. Margin of Safety (MS).** The margin of safety is the excess of actual sales over break-even sales. It shows how much sales revenue can drop before the firm enters the loss zone.

$$\text{Margin of Safety (Rs.)} = \text{Sales} - \text{BEP}$$

$$\text{Margin of Safety (Rs.)} = 4,00,000 - 3,63,636.36 = \text{Rs. } 36,363.64$$

Cross-checking with the profit formula confirms the exact figure:

$$\text{Margin of Safety (Rs.)} = \frac{P}{\text{P/V ratio}} = \frac{10,000}{27.5\%} = \frac{10,000 \times 100}{27.5} = \frac{4,00,000}{11} = \text{Rs. } 36,363.64$$

Expressed as a percentage of total sales, the margin of safety ratio is $\frac{36,363.64}{4,00,000} \times 100 = 9.09\%$. Because this cushion is narrow at just under 10%, a small fall in sales volume or selling price would quickly wipe out the Rs. 10,000 profit.

**Final Answer (3): Margin of Safety = Rs. 36,363.64 (or 9.09% of sales)**

![Break-even chart showing BEP at Rs. 3,63,636.36 and Margin of Safety of Rs. 36,363.64](../../../../../../assets/pyq-images/shared-2nd-year-managerial-economics/2025-jul-main__6-bep-cvp-numerical.jpg)

**Managerial summary and sensitivity.** Summarizing the three computed metrics alongside their managerial interpretation highlights the firm's operating position:

| Metric | Value | Practical meaning |
|---|---|---|
| Contribution ($C$) | Rs. 1,10,000 | Surplus over variable cost available for fixed cost and profit |
| P/V Ratio | 27.5% | Share of each sales rupee retained as contribution |
| Break-Even Point (BEP) | Rs. 3,63,636.36 | Minimum sales needed to achieve zero profit and zero loss |
| Margin of Safety ($MS$) | Rs. 36,363.64 (9.09%) | Buffer above BEP before the firm enters the loss zone |

On the break-even chart, any sales volume below Rs. 3,63,636.36 lies in the **loss zone** because total cost exceeds total revenue, whereas sales above Rs. 3,63,636.36 enter the **profit zone**. To widen the narrow 9.09% margin of safety, management can raise selling price or lower variable cost per unit—both of which lift the P/V ratio and reduce BEP—or cut fixed cost, which lowers BEP directly while keeping the P/V ratio unchanged.

</details>

<details>
<summary>

**Q2** · <span class="pyq-badge long">10 marks</span> · June 2025, Class Test-II (CSE)

Examine the production function of three stages.

</summary>

**What the three-stage production function means.** A **production function** expresses the technical relationship between physical inputs employed and the maximum physical output obtained during a given period under existing technology: $Q = f(L, K)$ for labour $L$ and capital $K$. In the short run, machinery and plant capacity stay fixed while management varies labour. Under the **Law of Variable Proportions**, adding successive units of the variable factor to fixed factors causes marginal product first to rise, then to diminish, and finally to turn negative, dividing short-run production into three distinct stages.

**Why output changes across stages.** Fixed capital such as a workshop or machine line requires a minimum crew for efficient division of labour. When workers are scarce, capital sits idle; as workers increase, specialization raises productivity; beyond plant capacity, overcrowding causes interference and falling output. Economists track this behaviour through three measures: **Total Product ($TP$)** (total physical output), **Average Product ($AP = \frac{TP}{L}$)** (output per worker), and **Marginal Product ($MP_n = TP_n - TP_{n-1}$)** (extra output from the $n$-th worker).

![Three stages of the Law of Variable Proportions plotting TP, AP, and MP curves against labour](../../../../../../assets/pyq-images/shared-2nd-year-managerial-economics/2025-jun-mid2__2-three-stages-production.jpg)

**How the three stages behave.** Consider a fixed plant operated by one to eight workers as shown in the schedule below.

| Labour ($L$) | Total Product ($TP$) | Average Product ($AP$) | Marginal Product ($MP$) | Stage and trend |
|---|---|---|---|---|
| 1 | 8 | 8.00 | 8 | Stage I: $AP$ rises, $MP$ rises |
| 2 | 20 | 10.00 | 12 | Stage I: $AP$ rises, $MP$ rises |
| 3 | 36 | 12.00 | 16 | Stage I: $MP$ reaches peak |
| 4 | 48 | 12.00 | 12 | Boundary I/II: $AP = MP$ (max $AP$) |
| 5 | 55 | 11.00 | 7 | Stage II: $TP$ rises, $AP$ and $MP$ fall |
| 6 | 60 | 10.00 | 5 | Stage II: diminishing returns |
| 7 | 60 | 8.57 | 0 | Boundary II/III: max $TP$, $MP = 0$ |
| 8 | 56 | 7.00 | $-4$ | Stage III: $TP$ falls, $MP$ negative |

**1. Stage I: Increasing returns ($L = 1$ to $4$).** Fixed equipment is initially underutilized, so adding workers enables task specialization and raises output per unit of capital. $MP$ climbs to its peak of 16 units at $L = 3$, causing $TP$ to rise at an increasing rate up to $L = 3$ and then at a decreasing rate. $AP$ rises throughout this stage until it reaches its maximum of 12 units at $L = 4$, where $AP = MP$. A rational firm does not stop here because fixed plant remains underused and expanding labour still increases average efficiency up to the boundary.

**2. Stage II: Diminishing returns ($L = 4$ to $7$).** Beyond four workers, each added worker receives less machinery support, so $MP$ falls continuously from 12 down to 0 and $AP$ drops from 12 to 8.57 (with $MP < AP$). Because $MP$ remains positive, $TP$ continues climbing at a diminishing rate until it reaches its peak of 60 units at $L = 7$, where $MP = 0$. Stage II is the **rational zone of operation**: a profit-maximizing manager always chooses a labour level inside Stage II by comparing marginal output value against the wage rate.

**3. Stage III: Negative returns ($L > 7$).** Adding an eighth worker overcrowds the fixed floor and creates coordination delays. $MP$ becomes negative ($-4$ at $L = 8$), $AP$ falls to 7.00, and $TP$ drops from 60 to 56. No rational producer operates in Stage III because hiring extra labour increases wage bills while shrinking total output.

**Conclusion.** The three-stage production function explains why short-run output first accelerates under specialization, then slows under diminishing marginal returns, and finally declines under congestion. Managers avoid Stage I's underutilized capacity and Stage III's negative marginal product, operating strictly within Stage II where both fixed and variable factors are used productively.

</details>

<details>
<summary>

**Q4** · <span class="pyq-badge long">10 marks</span> · June 2025, Class Test-II (CSE)

Calculate BEP and Margin of safety from the following details
Sales: Rs.3,00,000, Fixed expenses: Rs.75,000, Variable expenses:Rs.2,00,000

</summary>

Break-Even Analysis and Cost-Volume-Profit (CVP) relationships allow managers to determine the minimum revenue needed to cover all costs and to measure the revenue cushion above that threshold. Because physical output and unit selling price are not provided in this problem, both the Break-Even Point (BEP) and the Margin of Safety (MS) are computed in terms of sales value (Rupees) using the Profit-Volume (P/V) ratio.

**Given data.** From the financial records provided:

- Actual Sales ($S$) = $\text{Rs. } 3{,}00{,}000$
- Fixed Expenses ($FC$) = $\text{Rs. } 75{,}000$
- Variable Expenses ($VC$) = $\text{Rs. } 2{,}00{,}000$

**Step 1: Contribution and net profit.** In marginal costing, variable expenses are deducted from sales revenue to obtain **Contribution ($C$)**, which first recovers fixed expenses and then yields **Net Profit ($P$)**.

$$C = S - VC = 3{,}00{,}000 - 2{,}00{,}000 = \text{Rs. } 1{,}00{,}000$$

$$P = C - FC = 1{,}00{,}000 - 75{,}000 = \text{Rs. } 25{,}000$$

These relationships can be arranged in a marginal income statement:

| Particulars | Amount (Rs.) | Share of Sales (%) |
|---|---|---|
| Sales ($S$) | 3,00,000 | 100.00% |
| Less: Variable Expenses ($VC$) | 2,00,000 | 66.67% |
| **Contribution ($C = S - VC$)** | **1,00,000** | **33.33%** |
| Less: Fixed Expenses ($FC$) | 75,000 | 25.00% |
| **Net Profit ($P = C - FC$)** | **25,000** | **8.33%** |

**Step 2: Profit-Volume (P/V) ratio.** The P/V ratio expresses total contribution as a proportion of total sales. Computing it accurately is essential before determining the break-even revenue.

$$\text{P/V ratio} = \frac{C}{S} \times 100 = \frac{1{,}00{,}000}{3{,}00{,}000} \times 100 = \frac{1}{3} \times 100 = 33.33\%$$

Retaining the exact fraction $\frac{1}{3}$ (or $33\frac{1}{3}\%$) rather than a truncated decimal like $0.3333$ prevents small Rupee rounding discrepancies in the subsequent BEP and Margin of Safety divisions.

**Step 3: Break-Even Point (BEP).** The Break-Even Point is the sales volume at which total contribution equals fixed expenses, resulting in zero profit and zero loss. Dividing fixed expenses by the P/V ratio yields break-even sales in Rupees.

$$\text{BEP (Rs.)} = \frac{FC}{\text{P/V ratio}} = \frac{75{,}000}{1/3} = 75{,}000 \times 3 = \text{Rs. } 2{,}25{,}000$$

Alternatively, applying the direct aggregate formula gives the identical figure:

$$\text{BEP (Rs.)} = \frac{FC \times S}{S - VC} = \frac{75{,}000 \times 3{,}00{,}000}{1{,}00{,}000} = \text{Rs. } 2{,}25{,}000$$

Verification confirms that at sales of $\text{Rs. } 2{,}25{,}000$, variable expenses are two-thirds of sales ($\text{Rs. } 1{,}50{,}000$) and contribution equals $\text{Rs. } 75{,}000$, which exactly covers fixed expenses and leaves zero profit.

**Final answer: Break-Even Point (BEP) = Rs. 2,25,000**

**Step 4: Margin of Safety (MS).** The Margin of Safety measures how far actual sales exceed break-even sales, showing the maximum drop in revenue the business can absorb before suffering a loss.

$$\text{MS (Rs.)} = \text{Actual Sales} - \text{BEP} = 3{,}00{,}000 - 2{,}25{,}000 = \text{Rs. } 75{,}000$$

The result can be cross-checked directly from net profit and the P/V ratio, because every rupee of sales above the break-even level earns profit at the P/V ratio rate:

$$\text{MS (Rs.)} = \frac{P}{\text{P/V ratio}} = \frac{25{,}000}{1/3} = 25{,}000 \times 3 = \text{Rs. } 75{,}000$$

Expressed as a percentage of current revenue, the Margin of Safety ratio is:

$$\text{MS Ratio} = \frac{\text{MS}}{\text{Actual Sales}} \times 100 = \frac{75{,}000}{3{,}00{,}000} \times 100 = 25\%$$

**Final answer: Margin of Safety = Rs. 75,000 (25% of sales)**

**Conclusion.** The firm breaks even once sales reach $\text{Rs. } 2{,}25{,}000$ and enjoys a $\text{Rs. } 75{,}000$ ($25\%$) safety cushion at its current $\text{Rs. } 3{,}00{,}000$ revenue, meaning sales can decline by up to one-quarter before operations enter the loss zone.

</details>

## Medium answer (4 to 7 marks)

<details>
<summary>

**Q4(b)** · <span class="pyq-badge medium">4 marks</span> · July 2025, Main (Mech, CSE, Mining)

Write a note on the Cobb-Douglas production function.

</summary>

The **Cobb-Douglas production function**, formulated by Paul H. Douglas and C. W. Cobb for manufacturing, is an empirical long-run production function relating physical output $P$ to two variable inputs—capital ($C$) and labour ($L$):

$$
P = A C^\alpha L^{1-\alpha}
$$

Here, $A > 0$ is a technology constant and $\alpha$ ($0 < \alpha < 1$) measures the output elasticity of capital, while $1 - \alpha$ measures the output elasticity of labour.

**Key features:**
- **Linear homogeneity and constant returns to scale:** Because the exponents sum to $\alpha + (1 - \alpha) = 1$, the function is linear homogeneous of degree one ($mP = F(mC, mL)$). Scaling both capital and labour by any positive factor $m$ scales total output $P$ by the same factor $m$.
- **Output elasticities:** Each exponent represents the percentage change in output from a one percent change in that input while holding the other constant.
- **Diminishing marginal returns:** Since $0 < \alpha < 1$, varying either capital or labour alone in the short run yields positive but diminishing marginal product.
- **Input substitutability and technology:** A higher technology constant $A$ raises output from the same inputs, while the multiplicative form generates smooth, downward-sloping, convex isoquants.

**Example.** Consider a factory with $P = 10 C^{0.4} L^{0.6}$, $C = 32$ machine units, and $L = 32$ workers. Initial output is $P_1 = 10(32)^{0.4}(32)^{0.6} = 320$ units. Doubling both inputs to $C' = 64$ and $L' = 64$ yields $P_2 = 10(64)^{0.4}(64)^{0.6} = 640$ units, confirming constant returns to scale.

</details>

## Short answer (1 to 3 marks)

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · May 2026, Class Test-II (CSE)

What do you mean by production?

</summary>

**Production** is the process of converting physical inputs into physical output over a specific time period under existing technology. In business and engineering operations, it combines five core factors—land ($N$), labour ($L$), capital ($K$), machinery ($M$), and raw materials ($R$)—expressed technically as $Q = f(L, K, N, M, R)$, to create goods or utility through single-output tasks like brick making, multi-stage processing, or multi-production refining.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · May 2026, Class Test-II (CSE)

Explain different types of markets?

</summary>

A market is any setting where buyers and sellers exchange goods and establish a price. Based on seller count, product differentiation, and entry barriers, markets take four main structures: **Perfect Competition** (many price-taking sellers of homogeneous goods with free entry), **Monopoly** (a single price-making seller of a unique good, such as Indian Railways), **Monopolistic Competition** (many sellers offering differentiated substitutes with limited price control), and **Oligopoly** or **Duopoly** (few or two sellers with strategic pricing, such as OPEC).

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · July 2025, Main (Mech, CSE, Mining)

State about the Monopoly market.

</summary>

A **monopoly** is a market structure in which a single producer controls a unique product without close substitutes across many buyers, protected by high or legal entry barriers. Acting as a price-maker facing a downward-sloping demand curve ($AR$), the monopolist determines equilibrium output where $MR = MC$ and reads price $P^*$ vertically on $AR$, often earning persistent supernormal profit. For example, Indian Railways operates as a state monopoly.

</details>

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · July 2025, Main (Mech, CSE, Mining)

Give out the formula for the Margin of safety.

</summary>

**Margin of safety ($MS$)** is the excess of actual or budgeted sales over the break-even point ($BEP$), showing how far sales can fall before a firm incurs a loss. In units or rupees, its formulas are:

$$MS = \text{Sales} - \text{BEP}, \qquad MS\text{ (Rs.)} = \frac{P}{\text{P/V ratio}}$$

where $P$ is actual profit and $\text{P/V ratio}$ is the profit-volume ratio. For example, if sales are ₹1,50,000 and $BEP$ is ₹70,000, the margin of safety is ₹80,000.

</details>

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · June 2025, Class Test-II (CSE)

Define production function.

</summary>

A **production function** expresses the technical relationship between the quantities of physical inputs employed and the maximum physical output obtained during a given time period under existing technology. Written generally as $Q = f(L, K, N, M, R)$ or simplified as $Q = f(L, K)$ using labour $L$ and capital $K$, it shows how physical inputs combine to produce output $Q$ without reference to financial costs.

</details>

<details>
<summary>

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · June 2025, Class Test-II (CSE)

Give out the formula of Average product and marginal product.

</summary>

**Average Product ($AP$)** is the physical output produced per unit of labour ($L$), whereas **Marginal Product ($MP$)** is the extra output obtained from employing one additional unit of labour:

$$AP = \frac{TP}{L}, \qquad MP_n = TP_n - TP_{n-1}$$

Here $TP$ is Total Product and $TP_{n-1}$ is total output with one fewer worker. For example, if $1$ worker yields $8$ units and $2$ workers yield $20$ units, then $AP = \frac{20}{2} = 10$ units per worker and $MP_2 = 20 - 8 = 12$ units per worker.

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · June 2025, Class Test-II (CSE)

What is an iso-cost Curve?

</summary>

An **isocost curve** (also called an **isocost line**) represents every combination of labour ($L$) and capital ($K$) a firm can buy for a fixed cost outlay ($C$) at given input prices $w$ and $r$, written as $C = wL + rK$. In plain words, it acts as the firm's budget line for inputs: its slope $-w/r$ reflects relative input prices, and raising $C$ shifts the line parallel outward.

</details>

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · June 2025, Class Test-II (CSE)

What do you mean by margin of safety?

</summary>

**Margin of Safety** ($MS$) is the excess of actual sales over the break-even point ($BEP$), measured in units or rupees as $MS = \text{Sales} - \text{BEP} = \frac{P}{\text{P/V ratio}}$. In plain words, it shows how much sales can fall before a firm crosses from the profit zone into the loss zone; a larger margin of safety means greater earnings stability and lower business risk.

</details>
