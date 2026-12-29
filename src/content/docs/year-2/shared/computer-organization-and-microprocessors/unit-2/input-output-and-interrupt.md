---
title: "Input-Output Configuration and Interrupt Cycle"
description: "Basic Computer serial I/O registers and flags, input-output instructions, interrupt flip-flop hardware, and the RT0–RT2 interrupt cycle."
---

A processor executes instructions far faster than a keyboard sends characters or a printer accepts them. Connecting a terminal directly to the bus would drop data or stall execution. The Basic Computer bridges this speed gap with two 8-bit registers, two 1-bit flags, and an interrupt cycle.

:::note[Definition]
An **interrupt cycle** is a three-step hardware sequence entered between instructions when an enabled I/O flag is set. It saves `PC` at memory address `0` and jumps to address `1`.
:::

## Input-Output Configuration

The terminal's keyboard and printer connect through a **serial communication interface** that converts between serial bits and 8-bit characters. As listed in [Instruction Codes, Computer Registers, and Instructions](../instruction-codes-registers-and-instructions/), `INPR` buffers input for `AC(0–7)` and `OUTR` buffers output from `AC(0–7)`.

```mermaid
flowchart LR
  KB["Keyboard"] -->|"serial"| TX["Transmitter"]
  TX --> INPR["INPR (8-bit)"]
  INPR -->|"INP"| AC["AC(0-7)"]
  AC -->|"OUT"| OUTR["OUTR (8-bit)"]
  OUTR --> RX["Receiver"]
  RX -->|"serial"| PR["Printer"]
  TX -.->|"set 1"| FGI["FGI"]
  PR -.->|"set 1"| FGO["FGO"]
```

Two 1-bit flags synchronize transfers so neither side overwrites unread data:

1. **Input handshake (`FGI`):** Initially `0`. A keypress shifts an 8-bit code into `INPR` and sets `FGI` to `1`, blocking new input until the CPU reads `INPR` and clears `FGI` to `0`.
2. **Output handshake (`FGO`):** Initially `1` (printer ready). The CPU loads `OUTR` from `AC(0–7)` and clears `FGO` to `0`; after printing, the interface sets `FGO` back to `1`.

## Input-Output Instructions and Program-Controlled I/O

All I/O instructions have opcode bits `1111` ($D_7 = 1$, $I = 1$) and execute at $T_3$, as covered in [Timing and Control Unit and the Instruction Cycle](../timing-control-and-instruction-cycle/). With common control $p = D_7 I T_3$ and bit $B_i = IR(i)$, every I/O instruction also executes $p: SC \leftarrow 0$.

| Mnemonic | Hex | Bit | RTL micro-operation |
|---|---|---|---|
| `INP` | `F800` | $B_{11}$ | $pB_{11}: AC(0\text{--}7) \leftarrow INPR,\ FGI \leftarrow 0$ |
| `OUT` | `F400` | $B_{10}$ | $pB_{10}: OUTR \leftarrow AC(0\text{--}7),\ FGO \leftarrow 0$ |
| `SKI` | `F200` | $B_9$ | $pB_9:$ if ($FGI = 1$) then $PC \leftarrow PC + 1$ |
| `SKO` | `F100` | $B_8$ | $pB_8:$ if ($FGO = 1$) then $PC \leftarrow PC + 1$ |
| `ION` | `F080` | $B_7$ | $pB_7: IEN \leftarrow 1$ |
| `IOF` | `F040` | $B_6$ | $pB_6: IEN \leftarrow 0$ |

In **program-controlled I/O**, software polls a flag in a tight loop (`SKI`, `BUN`, `INP`). Because the flag stays `0` between slow keystrokes, the CPU wastes most cycles polling. Priority interrupts, DMA, and I/O processors are covered in [Modes of I/O Transfer, Priority Interrupt, and I/O Processor](../../unit-4/io-modes-of-transfer-and-priority-interrupt/).

## Interrupt Cycle Hardware and RTL

Two 1-bit flip-flops replace polling: `IEN` (enable, set by `ION`, cleared by `IOF`) and `R` (interrupt flip-flop). While $R = 0$, the hardware sets `R` whenever $T_0, T_1, T_2$ are inactive, interrupts are enabled, and either flag is set:

$$T_0' T_1' T_2' (IEN)(FGI + FGO): \quad R \leftarrow 1$$

Because `R` chooses between fetching an instruction and handling an interrupt, fetch and decode must be gated with $R'$. When `R = 1`, the next $T_0$ enters the interrupt cycle:

$$
\begin{aligned}
R'T_0 &: \quad AR \leftarrow PC \\
R'T_1 &: \quad IR \leftarrow M[AR], \quad PC \leftarrow PC + 1 \\
R'T_2 &: \quad D_0,\dots,D_7 \leftarrow \text{Decode } IR(12\text{--}14), \quad AR \leftarrow IR(0\text{--}11), \quad I \leftarrow IR(15) \\[6pt]
RT_0 &: \quad AR \leftarrow 0, \quad TR \leftarrow PC \\
RT_1 &: \quad M[AR] \leftarrow TR, \quad PC \leftarrow 0 \\
RT_2 &: \quad PC \leftarrow PC + 1, \quad IEN \leftarrow 0, \quad R \leftarrow 0, \quad SC \leftarrow 0
\end{aligned}
$$

```mermaid
flowchart TD
  S(["R = 0?"]) -->|"Yes"| F["Fetch and decode (R'T0-R'T2)"]
  F --> E["Execute instruction"]
  E --> C(["IEN=1 and (FGI+FGO)=1?"])
  C -->|"Yes"| SR["R ← 1"]
  C -->|"No"| SC0["SC ← 0"]
  SR --> SC0
  S -->|"No (R = 1)"| RT0["RT0: AR ← 0, TR ← PC"]
  RT0 --> RT1["RT1: M[AR] ← TR, PC ← 0"]
  RT1 --> RT2["RT2: PC ← PC+1, IEN ← 0, R ← 0, SC ← 0"]
```

Unlike `BSA` in [Memory-Reference Instructions](../memory-reference-instructions/), which stores its return address inside the subroutine header, the interrupt cycle hardwires address `0`:

1. **Save return address ($RT_0, RT_1$):** `TR` captures `PC`, `AR` clears to `0`, `M[0]` receives `TR`, and `PC` clears to `0`.
2. **Vector and reset ($RT_2$):** `PC` becomes `1` to execute the branch stored at `M[1]`. Simultaneously `IEN`, `R`, and `SC` clear to `0`, blocking nested interrupts and resuming the instruction cycle.

The service routine ends with `ION` to re-enable interrupts and `BUN 0 I` to restore `PC` from `M[0]`.

## Worked Example: Interrupt Cycle Trace

Suppose the CPU finishes an instruction at `255` (`PC = 256`), `M[1]` holds `BUN 1120`, and `FGI` becomes `1` while `IEN = 1`, setting `R = 1`.

| Timing | `AR` | `TR` | `PC` | `M[0]` | `IEN` | `R` |
|---|---|---|---|---|---|---|
| Before $RT_0$ | — | — | `256` | old | `1` | `1` |
| After $RT_0$ | `0` | `256` | `256` | old | `1` | `1` |
| After $RT_1$ | `0` | `256` | `0` | `256` | `1` | `1` |
| After $RT_2$ | `0` | `256` | `1` | `256` | `0` | `0` |

Next, `R = 0` and $T_0 = 1$ fetch `BUN 1120` from `M[1]`. The routine executes `INP` (clearing `FGI`), `ION`, and `BUN 0 I` to resume at `256`.

:::caution[Common mistake]
Omitting `IEN ← 0` at $RT_2$ or forgetting $R'$ on $T_0\text{--}T_2$. With only one return slot (`M[0]`), leaving `IEN = 1` allows a second interrupt to overwrite `256` and lose the return address.
:::
