---
title: "Introduction to Microprocessors and 8085 Architecture"
description: "Differences between microprocessors and microcontrollers, Intel 8085 internal blocks, flags, pinout groups, and ALE bus demultiplexing."
---

Every general-purpose computer and embedded gadget runs on a programmable chip, but those roles need different integration. The Intel 8085 is a classic microprocessor: an 8-bit CPU leaving memory and I/O external.

## Microprocessors versus microcontrollers

A **microprocessor** contains only the central processing unit on a single integrated circuit. A **microcontroller** places that CPU on the same chip as memory, input/output ports, and timers, creating a self-contained computer tailored to one control task.

:::note[Definition]
A **microprocessor** is a programmable, clock-driven, register-based IC that fetches instructions from external memory, processes input data, and outputs results.
:::

| Attribute | Microprocessor | Microcontroller |
|---|---|---|
| On-chip hardware | CPU only | CPU, RAM, ROM, I/O, timers |
| Memory interface | External RAM and ROM | On-chip program and data memory |
| System cost | Higher chip count and board area | Lower total cost |
| Power usage | Higher (off-chip bus driving) | Lower, with sleep modes |
| Typical uses | Desktop PCs, industrial stations | Appliances, engine ECUs, sensors |

Microprocessors suit flexible, memory-heavy systems, while microcontrollers suit dedicated embedded control. See [8051 microcontroller architecture](../../unit-5/8051-microcontroller-architecture/) for a complete microcontroller design.

## Intel 8085 functional block diagram

The Intel 8085 is an 8-bit NMOS microprocessor in a 40-pin DIP package with a +5 V supply. Its 16-bit address bus accesses $2^{16} = 65{,}536$ bytes (64 KB). An internal divider halves the crystal frequency, so a 6 MHz crystal gives a 3 MHz clock.

```mermaid
flowchart TB
    INT["Interrupt Control"] --> BUS["8-bit Internal Data Bus"]
    SER["Serial I/O Control"] --> BUS
    ALU["ALU"] <--> BUS
    ACC["Accumulator A & Flags"] <--> ALU
    REG["Registers: B, C, D, E, H, L, SP, PC"] <--> BUS
    BUS --> IR["Instruction Register & Decoder"]
    IR --> TC["Timing and Control Unit"]
    TC -->|"Control Signals"| BUS
```

Five units share the internal 8-bit data bus:

- **ALU:** Performs 8-bit arithmetic and logic using Accumulator `A`, a temporary register, and the flags.
- **Register array:** Holds Accumulator `A`, six 8-bit general-purpose registers (B, C, D, E, H, L, pairable as BC, DE, HL), and 16-bit `SP` and `PC`.
- **Timing and control:** Decodes fetched opcodes and drives $\overline{\text{RD}}$, $\overline{\text{WR}}$, `ALE`, and $\text{IO}/\overline{\text{M}}$; see [8085 internal operations and timings](../8085-internal-operations-and-timings/) for machine-cycle waveforms.
- **Interrupt control:** Handles five interrupts in descending priority—non-maskable TRAP (0024H), then maskable RST 7.5 (003CH), RST 6.5 (0034H), RST 5.5 (002CH), and INTR.
- **Serial I/O control:** Shifts bit-by-bit data through `SID` (input) and `SOD` (output) pins.

## The 8085 flag register

The flag register holds five flip-flops updated by most arithmetic and logic instructions. Bits `D5`, `D3`, and `D1` are unused (don't care).

| Bit | Flag | Name | Set to 1 when |
|---|---|---|---|
| `D7` | `S` | Sign | Result bit `D7` is 1 (negative) |
| `D6` | `Z` | Zero | Result equals `00H` |
| `D5` | — | Unused | Don't care |
| `D4` | `AC` | Auxiliary carry | Carry moves from `D3` to `D4` |
| `D3` | — | Unused | Don't care |
| `D2` | `P` | Parity | Result has even number of 1-bits |
| `D1` | — | Unused | Don't care |
| `D0` | `CY` | Carry | Carry leaves `D7` or borrow occurs |

### Worked example: flags after `ADD B`

With `A = 9CH` and `B = 64H`, executing `ADD B` updates all five flags:

$$
\begin{aligned}
\text{9CH} &= 1001\;1100_2 \\
+ \text{64H} &= 0110\;0100_2 \\
\hline
\text{Result} &= 1\;0000\;0000_2 \;\Rightarrow\; \text{A} = \text{00H}
\end{aligned}
$$

Result `00H` sets `S = 0` and `Z = 1`. The lower nibble carries into `D4` (`AC = 1`), the upper nibble overflows out of `D7` (`CY = 1`), and zero 1-bits is even parity (`P = 1`). Assuming unused bits are 0, the flag byte is `0101 0101`, or `55H`.

:::caution[Common mistake]
`P = 1` means **even parity**, so `00H` (zero 1-bits) sets `P = 1`. Also, `AC` has no conditional jump instruction—it is used only by `DAA`.
:::

## Pinout groups and bus demultiplexing

To fit 16 address lines, 8 data lines, controls, interrupts, and power into 40 pins, Intel multiplexed `AD0`–`AD7` with the lower address byte. The pins form six groups.

| Pin group | Count | Key signals |
|---|---|---|
| Upper address bus | 8 | `A8`–`A15` (output only) |
| Address/data bus | 8 | `AD0`–`AD7` (bidirectional) |
| Control and status | 6 | `ALE`, $\overline{\text{RD}}$, $\overline{\text{WR}}$, $\text{IO}/\overline{\text{M}}$, `S1`, `S0` |
| Power and clock | 5 | $V_{CC}$, $V_{SS}$, `X1`, `X2`, `CLK (OUT)` |
| External control | 11 | Interrupts, $\overline{\text{INTA}}$, HOLD, HLDA, READY, $\overline{\text{RESET IN}}$, RESET OUT |
| Serial I/O | 2 | `SID`, `SOD` |

### Demultiplexing AD0–AD7 with ALE

External memory needs a stable address while data travels on `AD0`–`AD7`. An 8-bit transparent D-latch (**74LS373**) splits them using **ALE** (Address Latch Enable).

1. **Address phase (`T1`):** The 8085 places `A0`–`A7` on `AD0`–`AD7` and drives `ALE` high.
2. **Transparent window:** While `ALE` stays high, the latch outputs follow `AD0`–`AD7`.
3. **Address capture:** On the falling edge of `ALE`, the latch freezes `A0`–`A7` for the cycle.
4. **Data phase (`T2`–`T3`):** With `ALE` low, `AD0`–`AD7` carry data `D0`–`D7` under $\overline{\text{RD}}$ or $\overline{\text{WR}}$.

```mermaid
flowchart LR
    CPU["Intel 8085"] -->|"A8–A15"| AH["Upper Address Bus (A8–A15)"]
    CPU <-->|"AD0–AD7"| D["Data Bus (D0–D7)"]
    CPU -->|"AD0–AD7"| LATCH["74LS373 Latch"]
    CPU -->|"ALE"| LATCH
    LATCH -->|"A0–A7"| AL["Lower Address Bus (A0–A7)"]
```

Latched `A0`–`A7` and direct `A8`–`A15` together form a steady 16-bit address bus.
