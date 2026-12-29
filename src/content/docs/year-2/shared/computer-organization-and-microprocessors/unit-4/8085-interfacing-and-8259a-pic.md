---
title: "8085 Basic Interfacing and Intel 8259A PIC"
description: "Memory-mapped versus I/O-mapped interfacing, address decoding, and Intel 8259A programmable interrupt controller operation with the 8085."
---

The Intel 8085 shares its address, data, and control buses between memory and peripherals, so interface logic must separate both transfer types and assign device addresses. Because the 8085 has only one general-purpose maskable line (`INTR`), multi-interrupt systems add the Intel 8259A Programmable Interrupt Controller (PIC). General priority theory and daisy chaining appear in [Modes of I/O Transfer, Priority Interrupt, and I/O Processor](../io-modes-of-transfer-and-priority-interrupt/).

## Memory-mapped vs. I/O-mapped interfacing

An 8085 system treats peripheral registers either as memory locations or as a dedicated I/O space. That choice fixes the control signals, instructions, and decoding width.

| Feature | Memory-mapped I/O | I/O-mapped I/O |
|---|---|---|
| Address width | 16-bit (`0000H`–`FFFFH`) | 8-bit (`00H`–`FFH`) |
| Capacity | Shares 64 KB space | 256 input, 256 output ports |
| Control signals | $\overline{\text{MEMR}}$, $\overline{\text{MEMW}}$ | $\overline{\text{IOR}}$, $\overline{\text{IOW}}$ |
| Instructions | `LDA`, `STA`, `MOV`, `ADD M` | `IN`, `OUT` only |
| Data transfer | Any register | Accumulator `A` only |
| Decoding logic | Up to 16 lines | 8 lines |

I/O-mapped interfacing preserves the 64 KB memory space and uses compact 2-byte instructions, fitting controllers like the 8259A. Memory-mapped interfacing suits peripherals requiring arithmetic or pointer-based access.

## Control signals and address decoding

Three 8085 pins—$\text{IO}/\overline{\text{M}}$, $\overline{\text{RD}}$, and $\overline{\text{WR}}$—combine through OR gates (or a 74LS138 decoder) into four active-low strobes so memory never answers I/O instructions:

$$
\begin{aligned}
\overline{\text{MEMR}} &= \text{IO}/\overline{\text{M}} + \overline{\text{RD}}, & \overline{\text{MEMW}} &= \text{IO}/\overline{\text{M}} + \overline{\text{WR}} \\
\overline{\text{IOR}} &= \overline{\text{IO}/\overline{\text{M}}} + \overline{\text{RD}}, & \overline{\text{IOW}} &= \overline{\text{IO}/\overline{\text{M}}} + \overline{\text{WR}}
\end{aligned}
$$

During `IN` or `OUT`, the 8085 duplicates the 8-bit port address onto `A15`–`A8` and `A7`–`A0`, as shown in [8085 Internal Operations, Instructions, and Timings](../8085-internal-operations-and-timings/). Decoding generates $\overline{\text{CS}}$ in two ways:

- **Absolute (full) decoding:** every unused address line participates in generating $\overline{\text{CS}}$, giving each port one unique address with no shadow copies.
- **Partial decoding:** only selected upper lines are decoded while unused lines stay don't-cares, cutting gate count but creating alias (foldback) addresses.

For example, wiring `A0` to an 8259A and decoding `A7`–`A1` = `0010000` assigns exactly `20H` (`A0 = 0`) and `21H` (`A0 = 1`). Decoding only `A7`–`A4` = `0010` ignores `A3`–`A1`, creating eight alias pairs from `20H`/`21H` through `2EH`/`2FH`.

## Intel 8259A PIC architecture

The 8259A accepts eight interrupt inputs (`IR0`–`IR7`), resolves priority in hardware, and supplies a 3-byte `CALL` instruction to the 8085. Cascading one master with eight slaves supports 64 vectored interrupts.

```mermaid
flowchart LR
  IR["IR0-IR7"] --> IRR["IRR"]
  IMR["IMR"] --> PR["Priority Resolver"]
  IRR --> PR
  ISR["ISR"] --> PR
  PR --> CL["Control Logic"]
  CL --> CPU["8085 INTR/INTA"]
  RW["R/W Logic"] --> BUF["Data Bus Buffer"]
  BUF <--> CPU
  CAS["Cascade Buffer"] <--> CL
```

Each internal block handles one stage of interrupt processing:

- **Interrupt Request Register (IRR):** latches pending edge- or level-triggered requests on `IR0`–`IR7`.
- **In-Service Register (ISR):** tracks interrupt levels currently executing to block lower-priority preemption.
- **Interrupt Mask Register (IMR):** holds an 8-bit mask where `1` disables the matching `IR` line.
- **Priority Resolver:** inspects IRR, IMR, and ISR to pick the highest-priority unmasked request and assert `INT`.
- **Data Bus Buffer:** transfers command words, status bytes, and vector bytes between the 8259A and `D7`–`D0`.
- **Cascade Buffer/Comparator:** coordinates master and slaves via `CAS0`–`CAS2` and $\overline{\text{SP}}/\overline{\text{EN}}$.

## Command words and 8085 interfacing

Software configures the 8259A via `A0` and marker bits. Initialization Command Words (`ICW1`–`ICW4`) are written once in order after reset; Operation Command Words (`OCW1`–`OCW3`) run anytime afterwards.

| Word | `A0` | Marker | Function |
|---|---|---|---|
| `ICW1` | `0` | `D4 = 1` | Trigger mode, 4/8-byte spacing, single/cascade, `ICW4` flag, `A7`–`A5` |
| `ICW2` | `1` | — | Vector high byte (`A15`–`A8` in 8085 mode) |
| `ICW3` | `1` | Cascade | Master marks slave `IR` lines; slave stores 3-bit ID |
| `ICW4` | `1` | `IC4 = 1` | 8085/8086 mode, automatic EOI, buffered, special nested |
| `OCW1` | `1` | — | Writes or reads IMR (`1` masks, `0` enables) |
| `OCW2` | `0` | `D4D3 = 00` | End-of-Interrupt (EOI) and rotation commands |
| `OCW3` | `0` | `D4D3 = 01` | Read IRR/ISR, polling, and special mask mode |

After reset, the 8259A uses **fully nested mode** (`IR0` highest, `IR7` lowest). Other modes are **rotating priority** (avoids starvation), **special mask mode** (enables lower interrupts during a masked higher ISR), and **polled mode** (CPU checks status via `OCW3` without `INT`).

### Worked example: single 8259A at `20H`/`21H`

Connect `D7`–`D0` to the data bus, `INT` to `INTR`, $\overline{\text{INTA}}$ to $\overline{\text{INTA}}$, $\overline{\text{RD}}$/$\overline{\text{WR}}$ to $\overline{\text{IOR}}$/$\overline{\text{IOW}}$, `A0` to demultiplexed `A0` (see [Introduction to Microprocessors and 8085 Architecture](../microprocessors-microcontrollers-and-8085-architecture/)), and $\overline{\text{CS}}$ to the `20H`/`21H` decoder. For edge-triggered, 4-byte vectors starting at `8000H` (`IR0`=`8000H` to `IR7`=`801CH`) with no `ICW4`, enabling only `IR0` and `IR3`:

- **`ICW1 = 16H` (`00010110`):** `A7–A5 = 000`, `D4 = 1`, `LTIM = 0`, `ADI = 1`, `SNGL = 1`, `IC4 = 0`.
- **`ICW2 = 80H`:** sets the vector high byte to `80H`.
- **`OCW1 = 0F6H` (`11110110`):** clears bits 0 and 3 to enable `IR0` and `IR3`.

```asm title="init_8259a.asm"
MVI A, 16H      ; ICW1: edge, 4-byte interval, single, no ICW4
OUT 20H         ; Port 20H (A0 = 0)
MVI A, 80H      ; ICW2: vector high byte 80H
OUT 21H         ; Port 21H (A0 = 1)
MVI A, 0F6H     ; OCW1: enable IR0 and IR3 only
OUT 21H         ; Port 21H (A0 = 1)
EI              ; Enable 8085 INTR
```

When `IR3` triggers, three $\overline{\text{INTA}}$ pulses fetch `CDH` (`CALL`), low byte `0CH`, and high byte `80H`, jumping to `800CH`. The ISR writes non-specific EOI (`20H`) to `20H` before returning.

:::caution[Common mistake]
Forgetting to send EOI (`OUT 20H` with `A = 20H`) when automatic EOI is off leaves the ISR bit set and blocks all equal- or lower-priority interrupts. Also, IMR polarity is inverted: `1` masks an `IR` line and `0` enables it.
:::
