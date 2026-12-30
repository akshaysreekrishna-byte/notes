To evaluate whether the investment proposal is financially viable at a $12\%$ required discount rate, two discounted cash flow ($DCF$) techniques from capital budgeting are applied: **Net Present Value** ($NPV$) and **Profitability Index** ($PI$). Unlike traditional measures such as Payback Period, both methods account for the time value of money by converting future cash inflows into today's rupees.

**Given data and cash-flow treatment.**
The proposal requires an initial cash outlay of $I_0 = \text{Rs.\ }30{,}000$, has an expected economic life of $n = 5\text{ years}$, and carries a terminal scrap value of $S = \text{Rs.\ }2{,}000$ at the end of Year 5. The discount rate is $r = 12\%$, with given Present Value Factors ($PVF$) of $0.893$, $0.797$, $0.712$, $0.636$, and $0.567$ for Years 1 to 5.

Because the annual cash inflows are stated as **cash inflows after depreciation and after taxes** ($CFAT$), the non-cash depreciation tax shield and income tax liabilities are already incorporated into each year's figure. No further tax or depreciation adjustment is required before discounting. However, the terminal scrap value of ₹2,000 represents an additional real cash inflow recovered when the asset is disposed of at the end of Year 5. Therefore, the total Year 5 cash inflow used for discounting is:

$$
\text{Year 5 Total Cash Inflow} = \text{Rs.\ }20{,}000 + \text{Rs.\ }2{,}000 = \text{Rs.\ }22{,}000
$$

**Formulas and acceptance criteria.**
For each year $t$, the present value of the cash inflow is obtained by multiplying $CFAT_t$ by its $PVF_{12\%,t}$. Summing across all 5 years yields the total present value of inflows ($PV_{\text{in}}$):

$$
PV_{\text{in}} = \sum_{t=1}^{n} \left(CFAT_t \times PVF_{r,t}\right)
$$

The **Net Present Value** ($NPV$) subtracts the present value of the initial cash outflow ($PV_{\text{out}} = I_0$) from $PV_{\text{in}}$:

$$
NPV = PV_{\text{in}} - PV_{\text{out}}
$$

- **NPV decision rule:** Accept the proposal if $NPV > 0$ and reject if $NPV < 0$.

The **Profitability Index** ($PI$), also known as the benefit-cost ratio, divides $PV_{\text{in}}$ by $PV_{\text{out}}$ to measure the present value earned per rupee invested:

$$
PI = \frac{PV_{\text{in}}}{PV_{\text{out}}}
$$

- **PI decision rule:** Accept the proposal if $PI \ge 1$ and reject if $PI < 1$.

**Step 1: Present value of cash inflows.**
Multiplying each year's cash inflow (including the ₹2,000 scrap recovery in Year 5) by the $12\%$ present value factor gives the discounted cash inflows:

- Year 1: $\text{Rs.\ }20{,}000 \times 0.893 = \text{Rs.\ }17{,}860$
- Year 2: $\text{Rs.\ }10{,}000 \times 0.797 = \text{Rs.\ }7{,}970$
- Year 3: $\text{Rs.\ }5{,}000 \times 0.712 = \text{Rs.\ }3{,}560$
- Year 4: $\text{Rs.\ }3{,}000 \times 0.636 = \text{Rs.\ }1{,}908$
- Year 5 (operating inflow): $\text{Rs.\ }20{,}000 \times 0.567 = \text{Rs.\ }11{,}340$
- Year 5 (scrap value): $\text{Rs.\ }2{,}000 \times 0.567 = \text{Rs.\ }1{,}134$

Combining the Year 5 operating cash flow and scrap value gives a total Year 5 discounted inflow of $\text{Rs.\ }11{,}340 + \text{Rs.\ }1{,}134 = \text{Rs.\ }12{,}474$. These workings are summarized in the schedule below.

| Year | Cash Inflow after Taxes (₹) | Scrap Value (₹) | Total Cash Inflow (₹) | PV Factor at 12% | Present Value (₹) |
|---|---|---|---|---|---|
| 1 | 20,000 | — | 20,000 | 0.893 | 17,860 |
| 2 | 10,000 | — | 10,000 | 0.797 | 7,970 |
| 3 | 5,000 | — | 5,000 | 0.712 | 3,560 |
| 4 | 3,000 | — | 3,000 | 0.636 | 1,908 |
| 5 | 20,000 | 2,000 | 22,000 | 0.567 | 12,474 |
| **Total** | | | **60,000** | | **43,772** |

Thus, the total present value of cash inflows is $PV_{\text{in}} = \text{Rs.\ }43{,}772$.

**Step 2: Net Present Value ($NPV$).**
Subtracting the initial investment $PV_{\text{out}} = \text{Rs.\ }30{,}000$ from the total present value of inflows gives:

$$
NPV = \text{Rs.\ }43{,}772 - \text{Rs.\ }30{,}000 = \text{Rs.\ }13{,}772
$$

**Net Present Value ($NPV$) = ₹13,772.**

**Step 3: Profitability Index ($PI$).**
Dividing the total present value of inflows by the initial investment gives:

$$
PI = \frac{\text{Rs.\ }43{,}772}{\text{Rs.\ }30{,}000} = 1.4591 \approx 1.459
$$

**Profitability Index ($PI$) = 1.459.**

**Conclusion and recommendation.**
At a $12\%$ discount rate, the proposal generates a positive **Net Present Value of ₹13,772** ($NPV > 0$) and a **Profitability Index of 1.459** ($PI > 1$). This means the project recovers the ₹30,000 initial outlay, earns the required $12\%$ return, and adds ₹13,772 of net surplus wealth in today's rupees—returning ₹1.459 in present value for every rupee invested. Because both $NPV$ and $PI$ satisfy their acceptance thresholds, management should **accept the proposal**.
