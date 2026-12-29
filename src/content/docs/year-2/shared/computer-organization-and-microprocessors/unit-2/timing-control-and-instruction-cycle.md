---
title: "Timing and Control Unit and the Instruction Cycle"
description: "Hardwired control unit organization, timing signal generation, register control gates, and the Basic Computer instruction cycle from fetch through decode and T3 branching."
---

Every instruction in the Basic Computer is carried out as a sequence of small register transfers triggered by clock pulses. Without a central coordinator, registers would read stale values or collide on the common bus. The **hardwired control unit** provides that coordination by turning the current instruction bits and a step counter into exact timing and control signals.

:::note[Definition]
The **instruction cycle** is the repeating sequence of clock steps through which the CPU fetches an instruction from memory, decodes its opcode and addressing bit, locates its effective operand address, and executes the operation.
:::

## Hardwired control unit organization

In a hardwired control unit, fixed combinational logic generates control signals directly, unlike the stored-program approach in [Control Memory and Address Sequencing](../control-memory-and-address-sequencing/). Using the registers from [Instruction Codes, Computer Registers, and Instructions](../instruction-codes-registers-and-instructions/), it decodes the opcode and step counter together.

```mermaid
flowchart LR
    IR["IR (16-bit)"] -->|"bits 12-14"| DEC3["3x8 Decoder"]
    IR -->|"bit 15"| IFF["I Flip-Flop"]
    IR -->|"bits 0-11"| GATES["Control Logic Gates"]
    SC["SC (4-bit)"] --> DEC4["4x16 Decoder"]
    DEC3 -->|"D0-D7"| GATES
    IFF -->|"I"| GATES
    DEC4 -->|"T0-T15"| GATES
    GATES -->|"LD, INR, CLR, Bus"| OUT["Registers & Memory"]
    GATES -->|"INR / CLR"| SC
```

- **Instruction decoder (3×8):** converts `IR(12–14)` into mutually exclusive lines $D_0\text{–}D_7$, where $D_7 = 1$ selects register-reference and I/O instructions.
- **Mode flip-flop (`I`):** latches `IR(15)` during decode to distinguish direct (`I = 0`) from indirect (`I = 1`) memory references.
- **Sequence counter (`SC`):** is a 4-bit counter that steps from `0000` to `1111` on clock edges to track the active micro-operation.
- **Timing decoder (4×16):** translates `SC` into timing signals $T_0\text{–}T_{15}$ so one time slot is active per clock period.
- **Control logic gates:** combine $D_0\text{–}D_7$, $T_0\text{–}T_{15}$, `I`, `IR(0–11)`, and flags to drive registers, buses, and memory.

## Generating control inputs for registers

Every register in the Basic Computer exposes synchronous `LD` (load), `INR` (increment), and `CLR` (clear) pins. The control logic gates synthesize each pin as a sum-of-products Boolean expression built from the RTL statements that modify that register.

$$
\begin{aligned}
\text{LD}(AR) &= T_0 + T_2 + D_7' I T_3 \\
\text{CLR}(AC) &= r B_{11}, \qquad \text{INR}(AC) = r B_5 \\
\text{CLR}(SC) &= r + p \quad (\text{plus memory-reference end terms})
\end{aligned}
$$

Here $r = D_7 I' T_3$ enables register-reference instructions, $p = D_7 I T_3$ enables I/O instructions, and $B_i = IR(i)$ selects bit $i$ of `IR(0–11)`. Thus `CLA` (`7800`) activates `CLR(AC)` through $rB_{11}$, while `INC` (`7020`) activates `INR(AC)` through $rB_5$. By default `SC` increments each clock pulse unless `CLR(SC)` resets it to `0000` to restart at $T_0$.

## Instruction cycle phases and RTL

The Basic Computer repeats four ordered phases: **fetch**, **decode**, **determine instruction type (and indirect address)**, and **execute**. The table below gives the complete RTL from $T_0$ through $T_3$ during normal instruction execution (when the interrupt flip-flop $R = 0$; interrupt handling is covered in [Input-Output Configuration and Interrupt Cycle](../input-output-and-interrupt/)).

| Phase | Control condition | RTL micro-operation | Next step |
| --- | --- | --- | --- |
| Fetch address | $T_0$ | $AR \leftarrow PC$ | Advance to $T_1$ |
| Fetch word | $T_1$ | $IR \leftarrow M[AR],\; PC \leftarrow PC + 1$ | Advance to $T_2$ |
| Decode | $T_2$ | $D_0\text{–}D_7 \leftarrow \text{Decode } IR(12\text{–}14)$, $AR \leftarrow IR(0\text{–}11)$, $I \leftarrow IR(15)$ | Branch at $T_3$ |
| Indirect | $D_7' I T_3$ | $AR \leftarrow M[AR]$ | Proceed to $T_4$ |
| Direct | $D_7' I' T_3$ | Nothing (effective address already in `AR`) | Proceed to $T_4$ |
| Register-ref | $D_7 I' T_3 = r$ | Execute register-ref operation, $SC \leftarrow 0$ | Restart at $T_0$ |
| I/O | $D_7 I T_3 = p$ | Execute I/O operation, $SC \leftarrow 0$ | Restart at $T_0$ |

```mermaid
flowchart TD
    T0["T0: AR ← PC"] --> T1["T1: IR ← M[AR], PC ← PC + 1"]
    T1 --> T2["T2: Decode D0-D7, AR ← IR(0-11), I ← IR(15)"]
    T2 --> D7(["D7 = 1?"])
    D7 -->|"Yes"| I1(["I = 1?"])
    D7 -->|"No"| I0(["I = 1?"])
    I1 -->|"Yes"| IO["T3 (p): Execute I/O, SC ← 0"]
    I1 -->|"No"| REG["T3 (r): Execute Reg-Ref, SC ← 0"]
    I0 -->|"Yes"| IND["T3: AR ← M[AR]"]
    I0 -->|"No"| EX["T4: Execute Memory-Ref"]
    IND --> EX
    IO --> T0
    REG --> T0
```

At $T_1$, the memory read and `PC` increment occur in the same clock cycle because `PC` has its own incrementer and does not share the bus read path. During $T_3$, execution of memory-reference instructions moves on to $T_4\text{–}T_6$ as detailed in [Memory-Reference Instructions](../memory-reference-instructions/), whereas register-reference operations such as `CLA` ($rB_{11}: AC \leftarrow 0$), `CLE` ($rB_{10}: E \leftarrow 0$), and `HLT` ($rB_0: S \leftarrow 0$) finish right inside $T_3$ and clear `SC`.

## Worked trace through T0–T3

Suppose `PC = 100` and memory holds `M[100] = 9200` (indirect `ADD`), `M[200] = 0350`, and `M[101] = 7020` (`INC`), with `AC = 0004`. Following the first instruction step by step shows how the decoders steer the cycle:

1. At $T_0$ (`SC = 0000`), `AR` loads `100` from `PC`.
2. At $T_1$ (`SC = 0001`), `IR` loads `M[100] = 9200`, and `PC` increments to `101`.
3. At $T_2$ (`SC = 0010`), `IR(12–14) = 001` activates $D_1$ (so $D_7 = 0$), `I` latches `IR(15) = 1`, and `AR` loads `200`.
4. At $T_3$ (`SC = 0011`), $D_7' I T_3 = 1$ executes $AR \leftarrow M[200] = 0350$, entering $T_4$ with the effective address in `AR`.

For the next instruction at `101` (`7020`), $T_0\text{–}T_2$ load `IR`, set $D_7 = 1$ and `I = 0`, and advance `PC` to `102`. At $T_3$, $rB_5 = 1$ increments `AC` to `0005` and asserts `CLR(SC)`, restarting the cycle at $T_0$ on the next clock edge.

:::caution[Common mistake]
Do not assume every instruction consumes all 16 timing slots ($T_0\text{–}T_{15}$). Because `SC` is cleared synchronously by `CLR(SC)` whenever an instruction completes, register-reference and I/O instructions finish in just 4 clock cycles ($T_0\text{–}T_3$), never stepping through $T_4\text{–}T_{15}$.
:::
