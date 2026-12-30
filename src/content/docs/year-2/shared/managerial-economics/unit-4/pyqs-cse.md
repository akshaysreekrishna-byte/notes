---
title: "PYQs: Unit 4: Capital Management and Capital Budgeting (CSE)"
---

Questions are grouped by marks. Click a question to see its answer.

## Frequently asked

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · <span class="pyq-badge hot">Asked 2 times</span> Jun/Jul 2026, Main (Civil, Mech, CSE), May 2026, Class Test-II (CSE)

What is working capital ?

</summary>

**Working capital** is the capital invested in running a firm's day-to-day operations over its continuous operating cycle, covering expenses such as salaries, raw materials, and consumables. In practice, it bridges the timing gap as cash moves through raw materials, work-in-progress, finished goods, and debtors before returning as cash, and is measured either as total current assets (gross working capital) or current assets minus current liabilities (net working capital).

</details>

## Long answer (8 or more marks)

<details>
<summary>

**Q6** · <span class="pyq-badge long">12 marks</span> · Jun/Jul 2026, Main (Civil, Mech, CSE)

The cost of the project is Rs.1,00,000 which has an expected life of 5 years with zero salvage value. The cash flows for the 5 years where as follows. You are required to calculate 1) Payback period 2) ARR 3) Net present value 4) Profitability index. The expected rate of return is 10%

| Year | Cash Inflows | PV factory 10 % |
|---|---|---|
| 1 | Rs.40,000 | .909 |
| 2 | Rs.35,000 | .823 |
| 3 | Rs.30,000 | .753 |
| 4 | Rs.50,000 | .683 |
| 5 | Rs.45,000 | .621 |

</summary>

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

</details>

<details>
<summary>

**Q2** · <span class="pyq-badge long">10 marks</span> · May 2026, Class Test-II (CSE)

What do you mean by funds? How funds are generated and their usages.

</summary>

**Meaning of funds.** In business finance, **funds** are the financial resources available for acquiring productive assets and running operations. **Capital mobilization** is the systematic raising of these resources through internal asset conversion, retained surpluses, or external equity and debt instruments. Every engineering enterprise needs funds before revenue arrives: machinery must be bought, materials stocked, salaries paid, and debt obligations met on time.

```mermaid
flowchart LR
    A["Internal Sources"] --> C["Business Funds"]
    B["External Sources"] --> C
    C --> D["Internal Applications"]
    C --> E["External Applications"]
```

**How funds are generated (Sources of funds).** Businesses generate funds from internal and external sources.

**1. Internal sources of funds.** Managers examine internal sources first because they avoid interest charges, flotation costs, and ownership dilution. Internal mobilization converts idle resources or surpluses into cash:
- **Sale of unproductive assets:** Idle, obsolete, or replaced machinery is sold for residual cash value.
- **Mortgaging of assets:** Land or buildings are pledged to a financier to borrow cash while continuing operational use.
- **Sale of unsold stocks:** Slow-moving warehouse stock left after product changes is cleared via discounts or promotions.
- **Sale of investments:** Surplus holdings in outside equity shares or mutual funds are liquidated when cash is needed.
- **Retained earnings:** Undistributed net profits from prior periods are ploughed back into the business instead of paying dividends.

**2. External sources of funds.** Because internal funds rarely cover major expansions or long-gestation projects, firms raise fresh external capital:
- **Equity shares:** Ownership shares sold to the public providing permanent capital, voting rights, and profit-based dividends.
- **Preference shares:** Shares carrying a fixed dividend rate with priority over equity holders in dividends and capital repayment.
- **Debentures:** Public debt certificates carrying a fixed interest rate and scheduled maturity date for principal repayment.
- **Term deposits:** Fixed-period public deposits accepted at an agreed interest rate for medium-term needs.
- **Specified financial institutions:** Long-term project loans from development institutions such as IDBI, ICICI, and IFCI.
- **Scheduled and commercial banks:** Short-term loans and working-capital credit from banks holding the firm's accounts.
- **Hand loans:** Temporary, informal borrowings from family, friends, and relatives to bridge urgent cash gaps.

**Usages of funds (Applications of funds).** Mobilized funds are deployed across internal operations and external repayments.

**1. Internal applications:**
- **Procurement of fixed assets:** Buying land, buildings, machinery, and vehicles for new projects or expansion.
- **Releasing of mortgages:** Repaying secured loans on due dates to restore clear asset ownership.
- **Payment of fixed expenses:** Meeting periodic obligations such as rent, taxes, interest, and monthly instalments.
- **Repayment of operational loans:** Settling institutional or bank borrowings supporting operations on time.
- **Day-to-day operations:** Paying ongoing outlays including salaries, vehicle expenses, and advertisements.

**2. External applications:**
- **Repayment of public investment calls:** Redeeming debentures, preference shares, mutual funds, and term deposits at maturity.
- **Repayment of financial institution loans:** Repaying long-term loans from IDBI, ICICI, and IFCI in chronological order.
- **Repayment of scheduled bank loans:** Clearing short-term bank loans and credit lines after due dates.
- **Repayment of hand loans:** Settling temporary loans from family, friends, and relatives once cash flow stabilizes.

**Example.** An engineering workshop needing Rs. 25,00,000 raises Rs. 9,00,000 internally (idle drill Rs. 2,00,000, unsold stock Rs. 1,50,000, mutual funds Rs. 2,50,000, retained earnings Rs. 3,00,000) and Rs. 16,00,000 externally (institutional loan Rs. 10,00,000, bank loan Rs. 4,00,000, hand loan Rs. 2,00,000). It deploys Rs. 23,50,000 internally (CNC lathe Rs. 18,00,000, mortgage release Rs. 3,00,000, taxes and instalments Rs. 1,50,000, salaries Rs. 1,00,000) and Rs. 1,50,000 externally to repay a term deposit, balancing total funds.

**Conclusion.** Sound fund management pairs low-cost internal mobilization with suitable external financing so productive assets expand while obligations are retired on schedule. Remember that mortgaging an asset is a source (cash inflow), whereas releasing a mortgage or buying assets is an application (cash outflow).

</details>

<details>
<summary>

**Q4** · <span class="pyq-badge long">10 marks</span> · May 2026, Class Test-II (CSE)

A firm is planning to invest in a project you are required to calculate payback period and net present value the companies required rate of return is 10% the initial investment is Rs.50,000 and expected life 5 years the net cash flows after taxes as follows:

| Year | Cash in flows (Rs. ) | Factor Value at 10 % |
|---|---|---|
| 1. | 14,000 | 0.909 |
| 2. | 16,000 | 0.826 |
| 3. | 18,000 | 0.751 |
| 4. | 20,000 | 0.683 |
| 5. | 25,000 | 0.621 |

</summary>

**Given Data**

The project requires an initial investment ($I_0$) of Rs. 50,000 with an expected life ($n$) of 5 years and a required rate of return ($r$) of 10%. The annual net cash flows after tax ($CFAT$) and the corresponding Present Value Factors ($PVF$) at 10% are provided for each year. Since the annual inflows vary from year to year, the project has uneven cash flows.

**1. Calculation of Payback Period ($PB$)**

The **Payback Period** ($PB$) is a traditional (non-discounted) capital budgeting method that measures the number of years required for cumulative cash inflows after tax to recover the initial investment. For uneven cash flows, we first accumulate $CFAT$ year by year until the initial outlay is just recovered:

$$PB = N + \frac{\text{Initial Investment} - \text{Cumulative CFAT at Year } N}{\text{CFAT in Year } (N + 1)}$$

where $N$ is the last complete year before the initial investment is fully recovered.

| Year | Cash Inflow / CFAT (Rs.) | Cumulative CFAT (Rs.) |
|---|---|---|
| 1 | 14,000 | 14,000 |
| 2 | 16,000 | 30,000 |
| 3 | 18,000 | 48,000 |
| 4 | 20,000 | 68,000 |
| 5 | 25,000 | 93,000 |

From the table, cumulative cash inflows reach Rs. 48,000 by the end of Year 3 and Rs. 68,000 by the end of Year 4. Therefore, full recovery occurs during Year 4, so $N = 3$ years.

- Unrecovered investment after Year 3: $\text{Rs. } 50{,}000 - \text{Rs. } 48{,}000 = \text{Rs. } 2{,}000$
- Cash inflow during Year 4: $\text{Rs. } 20{,}000$

Substituting into the uneven payback formula:

$$PB = 3 + \frac{50{,}000 - 48{,}000}{20{,}000} = 3 + \frac{2{,}000}{20{,}000} = 3 + 0.1 = 3.1\text{ years}$$

Converting the fractional year into months ($0.1 \times 12 = 1.2$ months), the payback period is **3.1 years** (or 3 years and 1.2 months). Because $3.1\text{ years}$ is shorter than the project life of 5 years, the investment recovers its cost well before completion, though this method ignores the time value of money and the remaining Rs. 25,000 inflow in Year 5.

**2. Calculation of Net Present Value ($NPV$)**

The **Net Present Value** ($NPV$) is a discounted cash flow (DCF) method that accounts for the time value of money. Each year's $CFAT_t$ is multiplied by its present value factor $PVF_{10\%,t}$ to obtain its present value ($PV_t$). Summing these values gives the total present value of cash inflows ($PV_{\text{in}}$), from which the initial investment ($PV_{\text{out}} = I_0$) is subtracted:

$$NPV = PV_{\text{in}} - PV_{\text{out}} = \sum_{t=1}^{n} \left(CFAT_t \times PVF_{r,t}\right) - I_0$$

| Year | Cash Inflow / CFAT (Rs.) | PV Factor at 10% | Present Value (Rs.) |
|---|---|---|---|
| 1 | 14,000 | 0.909 | 12,726 |
| 2 | 16,000 | 0.826 | 13,216 |
| 3 | 18,000 | 0.751 | 13,518 |
| 4 | 20,000 | 0.683 | 13,660 |
| 5 | 25,000 | 0.621 | 15,525 |
| **Total Present Value of Inflows ($PV_{\text{in}}$)** | | | **68,645** |

Step-by-step present value calculation:
- Year 1: $\text{Rs. } 14{,}000 \times 0.909 = \text{Rs. } 12{,}726$
- Year 2: $\text{Rs. } 16{,}000 \times 0.826 = \text{Rs. } 13{,}216$
- Year 3: $\text{Rs. } 18{,}000 \times 0.751 = \text{Rs. } 13{,}518$
- Year 4: $\text{Rs. } 20{,}000 \times 0.683 = \text{Rs. } 13{,}660$
- Year 5: $\text{Rs. } 25{,}000 \times 0.621 = \text{Rs. } 15{,}525$

Total Present Value of Cash Inflows ($PV_{\text{in}}$) $= 12{,}726 + 13{,}216 + 13{,}518 + 13{,}660 + 15{,}525 = \text{Rs. } 68{,}645$.

Subtracting the initial investment ($PV_{\text{out}} = \text{Rs. } 50{,}000$):

$$NPV = \text{Rs. } 68{,}645 - \text{Rs. } 50{,}000 = \text{Rs. } 18{,}645$$

**Final Answers and Decision**

Payback Period ($PB$) = **3.1 years** (3 years and 1.2 months)

Net Present Value ($NPV$) at 10% = **Rs. 18,645**

**Conclusion:** Under the NPV decision rule, an independent project is accepted whenever $NPV > 0$. Since the project generates a positive Net Present Value of Rs. 18,645 above the firm's 10% required rate of return and recovers its Rs. 50,000 outlay in 3.1 years, the firm should **accept** the project.

</details>

<details>
<summary>

**Q5** · <span class="pyq-badge long">12 marks</span> · July 2025, Main (Mech, CSE, Mining)

Calculate NPV and Profitability Index for the following Proposal When the discount Rate is 12%.

Details of the Proposal:
- Investment: Rs.30,000
- Scrap value: Rs.2,000
- Life of Investment: 5 years

| Year | Cash-inflow after taxes |
|---|---|
| 1 | 20,000 |
| 2 | 10,000 |
| 3 | 5,000 |
| 4 | 3,000 |
| 5 | 20,000 |

The above cash inflows are after depreciation and after taxes.

Note: PV at 12% are 0.893, 0.797, 0.712, 0.636, 0.567.

</summary>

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

</details>

<details>
<summary>

**Q3** · <span class="pyq-badge long">10 marks</span> · June 2025, Class Test-II (CSE)

Calculate Payback Period and NPV for the following Proposal
Initial Investment (Rs.)1,00,000, , Life of Investment- 5 years

| YEAR | Proposal |
|---|---|
| 1 | 40,000 |
| 2 | 30,000 |
| 3 | 30,000 |
| 4 | 40,000 |
| 5 | 35,000 |

Note: PV at 10% are 0.909, 0.826, 0.751, 0.683, 0.621

Above cash- inflows after depreciation and after taxes.

</summary>

**Given Values.**
- Initial Investment ($I_0$) = Rs. 1,00,000
- Life of Investment ($n$) = 5 years
- Discount Rate ($r$) = 10%
- Annual Cash Inflows After Tax ($CFAT$): Year 1 = Rs. 40,000; Year 2 = Rs. 30,000; Year 3 = Rs. 30,000; Year 4 = Rs. 40,000; Year 5 = Rs. 35,000
- Present Value Factors at 10% ($PVF_{10\%, t}$): Year 1 = 0.909; Year 2 = 0.826; Year 3 = 0.751; Year 4 = 0.683; Year 5 = 0.621

Since the table reports annual net cash inflows after depreciation and taxes with no separate tax rate or salvage value, these values are used directly as annual $CFAT$ for both capital budgeting methods.

**1. Payback Period ($PB$).**
The **Payback Period** measures the number of years required for cumulative $CFAT$ to recover the initial investment. Because the annual inflows are uneven, we accumulate $CFAT$ year by year and apply the uneven-cash-flow formula:

$$PB = N + \frac{\text{Initial Investment} - \text{Cumulative CFAT at Year } N}{\text{CFAT in Year } (N + 1)}$$

where $N$ is the last year before full recovery.

| Year ($t$) | Annual $CFAT$ (Rs.) | Cumulative $CFAT$ (Rs.) |
|---|---|---|
| 1 | 40,000 | 40,000 |
| 2 | 30,000 | 70,000 |
| 3 | 30,000 | 1,00,000 |
| 4 | 40,000 | 1,40,000 |
| 5 | 35,000 | 1,75,000 |

- At the end of Year 1, cumulative cash inflow is Rs. 40,000, leaving Rs. 60,000 unrecovered.
- At the end of Year 2, cumulative cash inflow reaches $\text{Rs. } 40{,}000 + \text{Rs. } 30{,}000 = \text{Rs. } 70{,}000$, leaving Rs. 30,000 unrecovered.
- During Year 3, the proposal generates Rs. 30,000, bringing cumulative cash inflow to $\text{Rs. } 70{,}000 + \text{Rs. } 30{,}000 = \text{Rs. } 1{,}00{,}000$.

Taking $N = 2$ years:

$$PB = 2 + \frac{1{,}00{,}000 - 70{,}000}{30{,}000} = 2 + \frac{30{,}000}{30{,}000} = 3\text{ years}$$

Thus, the initial investment of Rs. 1,00,000 is recovered completely in **3 years**. While this shows fast liquidity recovery within the 5-year project life, Payback Period ignores both the time value of money and the Rs. 75,000 earned in Years 4 and 5 after payback.

**2. Net Present Value ($NPV$) at 10%.**
The **Net Present Value** method accounts for the time value of money by discounting every future cash inflow back to today's rupees using the given 10% present value factors:

$$PV_{\text{in}} = \sum_{t=1}^{5} CFAT_t \times PVF_{10\%, t}, \qquad NPV = PV_{\text{in}} - I_0$$

Multiplying each year's cash inflow by its 10% present value factor gives:
- **Year 1:** $\text{Rs. } 40{,}000 \times 0.909 = \text{Rs. } 36{,}360$
- **Year 2:** $\text{Rs. } 30{,}000 \times 0.826 = \text{Rs. } 24{,}780$
- **Year 3:** $\text{Rs. } 30{,}000 \times 0.751 = \text{Rs. } 22{,}530$
- **Year 4:** $\text{Rs. } 40{,}000 \times 0.683 = \text{Rs. } 27{,}320$
- **Year 5:** $\text{Rs. } 35{,}000 \times 0.621 = \text{Rs. } 21{,}735$

| Year ($t$) | Annual $CFAT$ (Rs.) | $PVF$ at 10% | Present Value (Rs.) |
|---|---|---|---|
| 1 | 40,000 | 0.909 | 36,360 |
| 2 | 30,000 | 0.826 | 24,780 |
| 3 | 30,000 | 0.751 | 22,530 |
| 4 | 40,000 | 0.683 | 27,320 |
| 5 | 35,000 | 0.621 | 21,735 |
| **Total $PV_{\text{in}}$** | **1,75,000** | | **1,32,725** |

Summing the five discounted inflows gives total present value of cash inflows:

$$PV_{\text{in}} = 36{,}360 + 24{,}780 + 22{,}530 + 27{,}320 + 21{,}735 = \text{Rs. } 1{,}32{,}725$$

Subtracting the initial cash outflow ($I_0 = \text{Rs. } 1{,}00{,}000$):

$$NPV = \text{Rs. } 1{,}32{,}725 - \text{Rs. } 1{,}00{,}000 = +\text{Rs. } 32{,}725$$

**Decision and Interpretation.** Under the $NPV$ decision rule, an independent proposal is accepted when $NPV > 0$ because it earns more than the 10% cost of capital and adds net wealth in present rupees. Here, the proposal generates Rs. 32,725 in net present value across all five years and recovers its outlay in 3 years, so both criteria support **accepting** the proposal.

**Final Answer:** Payback Period ($PB$) = **3 years**; Net Present Value ($NPV$) = **Rs. 32,725** (Accept the proposal).

</details>

## Short answer (1 to 3 marks)

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · May 2026, Class Test-II (CSE)

Explain different types of capital?

</summary>

**Capital** is the total money invested in a business to acquire productive assets and finance daily operations. Managers classify it into four types by purpose and time horizon:

- **Fixed capital:** Invested once in permanent assets with multi-year lives, such as land, factory buildings, and CNC machines.
- **Long-term capital:** Funds phased multi-year expansions beyond 5 years (whereas medium-term capital spans 1 to 5 years).
- **Short-term capital:** Covers brief bridge needs up to 1 year, such as peak-season inventory.
- **Working capital:** Runs continuous day-to-day operations, including raw materials and salaries.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · July 2025, Main (Mech, CSE, Mining)

Restate the seasonal working capital along with a suitable example.

</summary>

**Seasonal working capital** is the extra short-term capital a firm requires only during peak demand periods or supply surges, over and above its continuous permanent working capital base. When seasonal demand rises, the firm temporarily expands its safety stocks, materials, and operating cash, then releases these funds once sales return to normal levels. For example, an air-conditioner plant needs seasonal working capital before summer to buy extra materials and hire temporary labour.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · June 2025, Class Test-II (CSE)

Differentiate between Gross working capital and Net working capital.

</summary>

| Basis | Gross Working Capital | Net Working Capital |
|---|---|---|
| Meaning | Total investment in current assets | Liquidity cushion above current liabilities |
| Components | Cash, raw materials, work-in-progress, finished goods, debtors | Current assets minus trade creditors, overdrafts, unpaid wages |
| Formula | $\text{Current Assets}$ | $\text{Current Assets} - \text{Current Liabilities}$ |
| Focus | Total funds tied in operations | Short-term solvency and liquidity |

Use gross working capital when planning total operating asset requirements, and net working capital when evaluating short-term liquidity and creditworthiness.

</details>
