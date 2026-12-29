---
title: "Direct Memory Access (DMA) and Intel 8257 Controller"
description: "How DMA bypasses the CPU via HOLD/HLDA, transfer modes, Intel 8257 architecture, pin signals, and 8085 interfacing."
---

Moving a block of bytes between a fast peripheral and memory through CPU instructions wastes clock cycles, because each byte passes through the accumulator. **Direct Memory Access (DMA)** lets a controller take over the system buses and transfer data directly between memory and I/O. For polling and interrupt-driven alternatives, see [Modes of I/O Transfer, Priority Interrupt, and I/O Processor](../io-modes-of-transfer-and-priority-interrupt/).

:::note[Definition]
**Direct Memory Access (DMA)** is a hardware transfer method in which a controller becomes bus master and moves data directly between I/O and memory, bypassing the CPU registers.
:::

## DMA handshake and transfer modes

In an 8085 system, the DMA controller drives `HOLD` high when a peripheral needs service. After its current machine cycle, the 8085 tri-states its address, data, and control lines (`IO/`$\overline{\text{M}}$, $\overline{\text{RD}}$, $\overline{\text{WR}}$) and asserts `HLDA`. When the transfer ends, the controller drops `HOLD`, the 8085 drops `HLDA`, and program execution resumes.

DMA controllers schedule bus ownership in three transfer modes.

| Transfer mode | Bus ownership | CPU impact | Best use |
| --- | --- | --- | --- |
| Burst (block) | Held until full block ends | Stalled for entire block | High-speed disks |
| Cycle stealing | Held for one byte transfer | Delayed one cycle per byte | Real-time systems |
| Transparent | Used during idle bus states | Zero program slowdown | Complex timing hardware |

## Intel 8257 architecture and registers

The **Intel 8257** is a 40-pin, +5 V programmable DMA controller with four independent channels (`CH0` to `CH3`). On an 8-bit data bus, an internal **First/Last (F/L) flip-flop** splits each 16-bit register access into two bytes: LSB first, then MSB. Asserting `RESET` or writing to the Mode Set register clears F/L to zero.

- **16-bit Address Register (`CH0`–`CH3`):** stores the starting memory address (`A15–A0`) and increments it after each byte.
- **16-bit Terminal Count Register (`CH0`–`CH3`):** puts count `N - 1` in `D13–D0` (up to 16,384 bytes) and mode in `D15–D14` (`00` verify, `01` DMA write, `10` DMA read, `11` illegal).
- **Mode Set Register (write-only, `8H`):** enables channels (`EN0–EN3`, `D0–D3`), sets rotating priority (`RP`, `D4`), extended write (`EW`, `D5`), TC stop (`TCS`, `D6`), and `CH2` auto-load from `CH3` (`AL`, `D7`).
- **Status Register (read-only, `8H`):** flags completed channels (`TC0–TC3`, `D0–D3`, cleared on read) and active `CH2` reload via update bit `UP` (`D4`).

## Intel 8257 pin signals

Each 8257 pin handles peripheral handshaking, 8085 bus takeover, or direct memory and I/O control.

| Signal | Direction | Function |
| --- | --- | --- |
| `HRQ` | Output | Drives 8085 `HOLD` to request the buses |
| `HLDA` | Input | Receives 8085 `HLDA` confirming bus release |
| `DRQ0`–`DRQ3` | Input | Active-high DMA requests from peripherals |
| $\overline{\text{DACK0}}$–$\overline{\text{DACK3}}$ | Output | Active-low acknowledges for granted channel |
| $\overline{\text{MEMR}}$, $\overline{\text{MEMW}}$ | Output | Active-low memory read/write strobes in DMA |
| $\overline{\text{IOR}}$, $\overline{\text{IOW}}$ | Bidirectional | Inputs in slave mode; outputs during DMA |
| `TC` | Output | Pulses high on the channel's final byte |
| `MARK` | Output | Pulses high after every 128th byte |
| `AEN` | Output | Disables CPU buffers; enables DMA latch |
| `ADSTB` | Output | Strobes `A15–A8` from `D7–D0` into latch |

## Interfacing with 8085 and DMA cycle sequence

The 8257 runs in **slave mode** while the 8085 programs offsets `0H`–`8H` through decoded $\overline{\text{CS}}$. In **master mode**, `AEN` isolates the 8085 buffers; the 8257 drives `A7–A0` directly and latches `A15–A8` from `D7–D0` via `ADSTB`.

```mermaid
flowchart LR
  P["Peripheral asserts DRQi"] --> H["8257 raises HRQ"]
  H --> C["8085 tri-states bus, asserts HLDA"]
  C --> S1["S1: Latch A15-A8 via ADSTB"]
  S1 --> S2["S2: Assert DACKi, read strobe"]
  S2 --> S3["S3: Write strobe, TC/MARK"]
  S3 --> S4["S4: Inc addr, dec TC count"]
```

Every DMA byte transfer executes across four clock states (`S1` to `S4`).

1. **S1 (address setup):** drives `A7–A0`, outputs `A15–A8` on `D7–D0`, and pulses `ADSTB` high.
2. **S2 (source read):** asserts $\overline{\text{DACK}i}$, then pulls $\overline{\text{MEMR}}$ low (DMA read) or $\overline{\text{IOR}}$ low (DMA write).
3. **S3 (destination write):** pulls $\overline{\text{IOW}}$ low (DMA read) or $\overline{\text{MEMW}}$ low (DMA write), extending one clock if `EW = 1`, and pulses `TC` or `MARK`.
4. **S4 (update):** drops strobes, increments address, decrements TC count, and clears `HRQ` when finished.

## Worked example: programming channel 0

Write 256 bytes from an I/O device to memory starting at `2000H` on `CH0`, with fixed priority, TC stop, and normal write timing.

**Step 1.** Write `2000H` to `CH0` Address Register: LSB `00H` first, then MSB `20H`.

**Step 2.** Count is $256 - 1 = 255 = \text{00FFH}$. For I/O-to-memory (**DMA write**), set `D15–D14 = 01`:
$$
\text{TC word} = (0100\ 0000\ 1111\ 1111)_2 = \text{40FFH}
$$
Write `FFH`, then `40H`, to `CH0` TC Register.

**Step 3.** Set `TCS = 1` (`D6`) and `EN0 = 1` (`D0`) in Mode Set, with other bits `0`:
$$
\text{Mode Set} = (0100\ 0001)_2 = \text{41H}
$$
Write `41H` to offset `8H`.

:::caution[Common mistake]
Do not load `N` instead of `N - 1` into the TC register (adds one extra byte), and remember direction is relative to memory: **DMA read** (`10`) reads *from* memory, while **DMA write** (`01`) writes *to* memory.
:::
