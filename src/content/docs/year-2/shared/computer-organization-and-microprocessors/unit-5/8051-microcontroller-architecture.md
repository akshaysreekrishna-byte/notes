---
title: "8051 Microcontroller Architecture"
description: "Intel 8051 Harvard architecture, block diagram, machine cycle timing, pins, internal memory map, SFRs, and I/O ports."
---

The Intel 8051 (MCS-51) integrates an 8-bit CPU, memory, timers, serial I/O, and parallel ports on one 40-pin chip. For how microcontrollers differ from microprocessors, see [microprocessors and microcontrollers](../../unit-4/microprocessors-microcontrollers-and-8085-architecture/). It uses a **Harvard architecture** with separate program and data memory spaces.

:::note[Definition]
A **Harvard architecture** separates program ROM and data RAM onto independent address spaces and buses, permitting simultaneous access and protecting code from accidental writes.
:::

## Internal block diagram and key features

An 8-bit ALU and control unit connect to on-chip peripherals over an internal bus. Features include 4 KB ROM, 128 B RAM, two 16-bit timers (`T0`, `T1`), a full-duplex UART, 32 I/O pins, and five interrupts with two priority levels. For family comparisons, see [8-bit microcontroller families](../8-bit-microcontroller-families-comparison/).

```mermaid
flowchart TB
  OSC["Oscillator and Timing"] --> CPU["8-bit CPU and ALU"]
  INT["Interrupt Control"] --> CPU
  CPU <--> ROM["4 KB On-Chip ROM"]
  CPU <--> RAM["128 B RAM and SFRs"]
  CPU <--> TMR["Timers 0 and 1"]
  CPU <--> SER["Serial Port (UART)"]
  CPU <--> BUS["Bus Control"]
  BUS <--> P02["Ports P0 and P2 (Addr/Data)"]
  BUS <--> P13["Ports P1 and P3 (I/O)"]
```

The interrupt block routes two external, two timer, and one serial interrupt to the CPU. Bus control multiplexes `P0` and `P2` for external memory access.

## Clock, machine cycle, and pin overview

An on-chip crystal oscillator connects to `XTAL1` (pin 19) and `XTAL2` (pin 18). Internally, one **machine cycle** contains 6 states (`S1`–`S6`), each divided into 2 phases (`P1`, `P2`), totaling **12 clock periods**.

$$T_{\text{MC}} = \frac{12}{f_{\text{osc}}}$$

An `11.0592 MHz` crystal divides evenly for standard UART baud rates such as 9600 bps, while `12 MHz` gives a 1 µs cycle:

$$T_{\text{MC}}(12\text{ MHz}) = \frac{12}{12 \times 10^6\text{ Hz}} = 1.0\text{ }\mu\text{s}$$

$$T_{\text{MC}}(11.0592\text{ MHz}) = \frac{12}{11.0592 \times 10^6\text{ Hz}} \approx 1.085\text{ }\mu\text{s}$$

Most instructions take 1–2 machine cycles; `MUL AB` and `DIV AB` take 4 cycles (4.34 µs at `11.0592 MHz`).

The 40-pin DIP groups pins as follows:

- **Power and clock:** `VCC` (40, +5 V), `GND` (20), `XTAL2` (18), and `XTAL1` (19) supply power and crystal connections.
- **Reset (`RST`, 9):** this active-HIGH input resets the CPU when held HIGH for at least 2 machine cycles (24 clocks).
- **Control:** `ALE` (30) latches `A0`–`A7` from `P0`; $\overline{\text{PSEN}}$ (29) strobes external ROM; $\overline{\text{EA}}$ (31) selects internal ROM (HIGH) or external ROM only (LOW).
- **I/O ports:** 32 bidirectional pins are grouped as `P1` (1–8), `P3` (10–17), `P2` (21–28), and `P0` (32–39).

## Internal memory organization and SFRs

The 8051 separates 4 KB internal ROM (`0000H`–`0FFFH`, expandable to 64 KB) from its 256-byte internal data space: RAM (`00H`–`7FH`) and directly addressed SFRs (`80H`–`FFH`); see [8051 instruction set and addressing modes](../8051-instruction-set-addressing-and-programming/).

| RAM Region | Range | Size | Role |
|---|---|---|---|
| Register Banks 0–3 | `00H`–`1FH` | 32 B | `R0`–`R7` banks selected by `RS1`, `RS0` |
| Bit-addressable RAM | `20H`–`2FH` | 16 B | 128 individual bits (`00H`–`7FH`) |
| Scratchpad RAM | `30H`–`7FH` | 80 B | General data and user stack |

On reset, Bank 0 (`00H`–`07H`) is active and `SP` resets to `07H`. SFRs ending in `0H` or `8H` are bit-addressable.

| SFR | Addr | Bit-addr | Function |
|---|---|---|---|
| `A` | `E0H` | Yes | Accumulator for ALU operations |
| `B` | `F0H` | Yes | Operand/result for `MUL` and `DIV` |
| `PSW` | `D0H` | Yes | Flags `CY`, `AC`, `F0`, `RS1`, `RS0`, `OV`, `-`, `P` |
| `SP` | `81H` | No | 8-bit stack pointer (grows upward) |
| `DPTR` | `82H`/`83H` | No | 16-bit data pointer (`DPL`/`DPH`) |
| `TMOD` | `89H` | No | Timer 0 and Timer 1 mode control |
| `TCON` | `88H` | Yes | Timer run/overflow and external INT flags |
| `SCON` | `98H` | Yes | Serial mode and TX/RX flags |
| `SBUF` | `99H` | No | Serial TX/RX data buffer |
| `IE` | `A8H` | Yes | Interrupt enable control |
| `IP` | `B8H` | Yes | Interrupt priority control |

Ports `P0` (`80H`), `P1` (`90H`), `P2` (`A0H`), and `P3` (`B0H`) are also bit-addressable SFRs.

## Four 8-bit I/O ports and alternate functions

All four ports reset to `FFH` as inputs. Ports `P1`–`P3` have internal pull-ups; `P0` is open-drain and needs external 10 kΩ pull-ups for general I/O.

- **Port 0 (`P0`, 32–39):** serves as general I/O with external pull-ups, or as the multiplexed `AD0`–`AD7` bus.
- **Port 1 (`P1`, 1–8):** provides dedicated quasi-bidirectional I/O with no alternate function.
- **Port 2 (`P2`, 21–28):** serves as general I/O, or outputs the high-byte address bus (`A8`–`A15`).
- **Port 3 (`P3`, 10–17):** serves as general I/O, and each pin doubles as a dedicated peripheral signal.

| Pin | Signal | Purpose |
|---|---|---|
| `P3.0` (10) | `RXD` | Serial receive input |
| `P3.1` (11) | `TXD` | Serial transmit output |
| `P3.2` (12) | $\overline{\text{INT0}}$ | External interrupt 0 |
| `P3.3` (13) | $\overline{\text{INT1}}$ | External interrupt 1 |
| `P3.4` (14) | `T0` | Timer 0 external input |
| `P3.5` (15) | `T1` | Timer 1 external input |
| `P3.6` (16) | $\overline{\text{WR}}$ | External RAM write strobe |
| `P3.7` (17) | $\overline{\text{RD}}$ | External RAM read strobe |

:::caution[Common mistake]
Since `SP` resets to `07H` and grows upward, the first `PUSH` writes to `08H` inside Bank 1 (`08H`–`0FH`). Relocate `SP` to `30H` or above at startup when using multiple banks. Also note `RST` is active-HIGH on the 8051, unlike the active-LOW reset on the 8085.
:::
