The project is evaluated using two traditional non-discounted techniques—**Payback Period** ($PB$) and **Average Rate of Return** ($ARR$)—and two discounted cash flow ($DCF$) techniques—**Net Present Value** ($NPV$) and **Profitability Index** ($PI$)—at the expected discount rate of $10\%$. Traditional methods assess liquidity and average accounting yield over the asset's life without adjusting for the time value of money, whereas $DCF$ methods convert future cash inflows into present values using the $10\%$ discount factors.

**Given data.**
- Initial cost of the project ($I_0$): ₹1,00,000
- Expected life ($n$): 5 years
- Salvage value ($S$): ₹0
- Expected rate of return ($r$): 10%
- Cash inflows ($CFAT$) for Years 1 to 5: ₹40,000, ₹35,000, ₹30,000, ₹50,000, and ₹45,000
- Printed PV factors at $10\%$: $0.909$, $0.823$, $0.753$, $0.683$, and $0.621$

**1. Payback Period ($PB$).**
The **Payback Period** measures the number of years required for cumulative cash inflows to recover the initial ₹1,00,000 outlay. Firms accept projects whose $PB$ does not exceed the management cut-off period and prefer shorter payback times for faster liquidity. Because the annual inflows are uneven, inflows are accumulated year by year until Year $N$, the last year before full recovery:

$$
PB = N + \frac{\text{Initial Investment} - \text{Cumulative } CFAT \text{ at Year } N}{CFAT \text{ in Year } (N + 1)}
$$

| Year | Cash Inflow (₹) | Cumulative Cash Inflow (₹) |
|---|---|---|
| 1 | 40,000 | 40,000 |
| 2 | 35,000 | 75,000 |
| 3 | 30,000 | 1,05,000 |
| 4 | 50,000 | 1,55,000 |
| 5 | 45,000 | 2,00,000 |

By the end of Year 2 ($N = 2$), ₹75,000 has been recovered. The remaining balance is $\text{Rs.\ }1{,}00{,}000 - \text{Rs.\ }75{,}000 = \text{Rs.\ }25{,}000$, which is recovered from Year 3's cash inflow of ₹30,000:

$$
PB = 2 + \frac{25{,}000}{30{,}000} = 2 + 0.8333 = 2.833\text{ years}
$$

Converting the decimal fraction to months gives $0.8333 \times 12 = 10\text{ months}$.

**Payback Period ($PB$) = 2.833 years (2 years 10 months).**

**2. Average Rate of Return ($ARR$).**
The Average Rate of Return expresses average annual return as a percentage of investment. Total cash inflows over 5 years equal ₹2,00,000, so the average annual cash inflow is:

$$
\text{Average Annual Cash Inflow} = \frac{\text{Rs.\ }2{,}00{,}000}{5} = \text{Rs.\ }40{,}000
$$

With zero salvage value, annual straight-line depreciation is $\frac{\text{Rs.\ }1{,}00{,}000 - 0}{5} = \text{Rs.\ }20{,}000$. Two investment-base conventions appear in unit notes, so both are reported below:

- **Class-notes convention:** Uses $\text{Average Investment} = \frac{\text{Cost}}{\text{Life}} = \frac{\text{Rs.\ }1{,}00{,}000}{5} = \text{Rs.\ }20{,}000$ and average $CFAT = \text{Rs.\ }40{,}000$:

$$
ARR_{\text{class}} = \frac{\text{Average Annual } CFAT}{\text{Initial Investment} / \text{Life}} \times 100 = \frac{40{,}000}{20{,}000} \times 100 = 200\%
$$

- **Standard accounting convention:** Uses $\text{Average Investment} = \frac{\text{Cost} + \text{Salvage}}{2} = \frac{\text{Rs.\ }1{,}00{,}000 + 0}{2} = \text{Rs.\ }50{,}000$. Evaluating on average cash inflows gives $\frac{40{,}000}{50{,}000} \times 100 = 80\%$. Deducting annual depreciation (₹20,000) from average $CFAT$ to obtain average accounting Profit After Tax ($\overline{PAT} = \text{Rs.\ }40{,}000 - \text{Rs.\ }20{,}000 = \text{Rs.\ }20{,}000$) yields the standard accounting $ARR$:

$$
ARR_{\text{std}} = \frac{\text{Average Annual } PAT}{\text{Average Investment}} \times 100 = \frac{20{,}000}{50{,}000} \times 100 = 40\%
$$

**Average Rate of Return ($ARR$) = 40% (standard PAT basis), 80% (standard inflow basis), or 200% (class-notes basis).**

**3. Net Present Value ($NPV$) at 10%.**
The **Net Present Value** measures the net wealth created in today's rupees by subtracting the initial cash outlay ($PV_{\text{out}} = I_0$) from the total present value of inflows ($PV_{\text{in}}$):

$$
NPV = PV_{\text{in}} - PV_{\text{out}} = \sum_{t=1}^{n} \left(CFAT_t \times PVF_{10\%,t}\right) - I_0
$$

Under the $NPV$ decision rule, an independent project is accepted if $NPV > 0$ and rejected if $NPV < 0$. Using the exact printed $10\%$ PV factors, each year's discounted cash inflow is:

- Year 1: $\text{Rs.\ }40{,}000 \times 0.909 = \text{Rs.\ }36{,}360$
- Year 2: $\text{Rs.\ }35{,}000 \times 0.823 = \text{Rs.\ }28{,}805$
- Year 3: $\text{Rs.\ }30{,}000 \times 0.753 = \text{Rs.\ }22{,}590$
- Year 4: $\text{Rs.\ }50{,}000 \times 0.683 = \text{Rs.\ }34{,}150$
- Year 5: $\text{Rs.\ }45{,}000 \times 0.621 = \text{Rs.\ }27{,}945$

| Year | Cash Inflow (₹) | Printed PV Factor (10%) | Present Value (₹) |
|---|---|---|---|
| 1 | 40,000 | 0.909 | 36,360 |
| 2 | 35,000 | 0.823 | 28,805 |
| 3 | 30,000 | 0.753 | 22,590 |
| 4 | 50,000 | 0.683 | 34,150 |
| 5 | 45,000 | 0.621 | 27,945 |
| **Total** | **2,00,000** | | **1,49,850** |

Subtracting the initial outlay ($PV_{\text{out}} = \text{Rs.\ }1{,}00{,}000$) from $PV_{\text{in}} = \text{Rs.\ }1{,}49{,}850$:

$$
NPV = \text{Rs.\ }1{,}49{,}850 - \text{Rs.\ }1{,}00{,}000 = \text{Rs.\ }49{,}850
$$

**Net Present Value ($NPV$) = ₹49,850.**

**4. Profitability Index ($PI$) at 10%.**
The **Profitability Index** (benefit-cost ratio) expresses the present value earned per rupee of initial investment, making it suitable for ranking proposals of different outlay sizes:

$$
PI = \frac{PV_{\text{in}}}{PV_{\text{out}}} = \frac{\text{Rs.\ }1{,}49{,}850}{\text{Rs.\ }1{,}00{,}000} = 1.4985 \approx 1.499
$$

Under the $PI$ decision rule, a project is accepted when $PI \ge 1$ and rejected when $PI < 1$.

**Profitability Index ($PI$) = 1.4985 (or 1.499).**

**Summary and decision.**

| Criterion | Computed Value | Decision Rule | Verdict |
|---|---|---|---|
| Payback Period ($PB$) | 2.833 years (2 years 10 months) | Accept if within cut-off period | Favourable liquidity |
| Average Rate of Return ($ARR$) | 40% (PAT) / 80% (inflow) / 200% (class) | Accept if above $10\%$ target rate | Accept |
| Net Present Value ($NPV$) | ₹49,850 | Accept if $NPV > 0$ | Accept |
| Profitability Index ($PI$) | 1.4985 | Accept if $PI \ge 1$ | Accept |

The project recovers its initial cost in $2\text{ years } 10\text{ months}$, earns an $ARR$ well above the $10\%$ expected return under every convention, creates ₹49,850 in net present value ($NPV > 0$), and returns ₹1.4985 in present value per rupee invested ($PI > 1$). Since all four capital budgeting criteria are satisfied, management should **accept the project**.
