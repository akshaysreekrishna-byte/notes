---
title: "Communication Standards: Serial RS-232 and USB"
description: "How RS-232 serial communication and USB work, including voltage levels, MAX232 interfacing, framing, topology, signaling, transfer types, and version speeds."
---

Microcontrollers exchange data with external devices over serial links because they need far fewer wires than parallel buses. Two foundational standards define opposite styles of serial I/O: **RS-232** for point-to-point links and **USB** for multi-device host-centric peripherals.

:::note[Definition]
**RS-232 (EIA/TIA-232)** is a point-to-point asynchronous serial standard using bipolar single-ended voltages. **USB** is a host-controlled serial bus using differential signaling and a tiered-star topology for up to 127 devices.
:::

## RS-232 serial standard

RS-232 uses **negative (inverted) logic** with higher voltage swings than TTL so signals survive noise over longer cables. A transmitter outputs **+5 V to +15 V** for logic `0` (**space**) and **−5 V to −15 V** for logic `1` (**mark**, the idle state). A receiver accepts **+3 V to +25 V** as `0` and **−3 V to −25 V** as `1`, giving a **2 V noise margin** and leaving **−3 V to +3 V** undefined.

### DB-9 pin signals and MAX232 level shifter

The standard PC connector is the **DB-9 (DE-9)**. Signals are named from the DTE (computer) view; a null-modem cable crosses `TXD` and `RXD` between two computers.

| Pin | Signal | Direction (DTE) | Role |
|---|---|---|---|
| 1 | `DCD` | Input | Data Carrier Detect from modem |
| 2 | `RXD` | Input | Serial data received |
| 3 | `TXD` | Output | Serial data transmitted |
| 4 | `DTR` | Output | Data Terminal Ready status |
| 5 | `GND` | Common | Signal voltage reference |
| 6 | `DSR` | Input | Data Set Ready status |
| 7 | `RTS` | Output | Request To Send handshake |
| 8 | `CTS` | Input | Clear To Send handshake |
| 9 | `RI` | Input | Ring Indicator from modem |

Microcontrollers such as the 8051 operate at **TTL levels** (0 V for `0`, +5 V for `1`), so connecting them directly to an RS-232 port fails and risks damage. The **MAX232** IC bridges both sides from a single **+5 V** supply using an internal charge pump with four external capacitors (1 µF typical). It provides two drivers and two receivers, automatically **inverting** logic while converting TTL levels to roughly ±10 V. For the 8051 internal `SCON` and `SBUF` registers that generate these serial streams, see [8051 Microcontroller Architecture](../8051-microcontroller-architecture/).

```mermaid
flowchart LR
  MCU["8051 MCU (TTL 0/5 V)"] -->|"TXD"| T1IN["MAX232 T1IN/T1OUT"]
  T1IN -->|"RS-232 (±10 V)"| RXD["PC DB-9 Pin 2 (RXD)"]
  TXD["PC DB-9 Pin 3 (TXD)"] -->|"RS-232 (±10 V)"| R1IN["MAX232 R1IN/R1OUT"]
  R1IN -->|"RXD"| MCU
```

### Asynchronous frame format and baud rate

Because RS-232 carries no separate clock line, both ends agree on a **baud rate**—symbols per second, equal to bits per second for binary signaling. Between characters the line rests at mark (`1`).

- **Start bit:** One space (`0`) bit marks frame start and aligns the receiver clock.
- **Data bits:** Five to eight payload bits (usually eight), sent least-significant bit first.
- **Parity bit:** Optional single bit (even or odd) for single-bit error detection.
- **Stop bit:** One, 1.5, or two mark (`1`) bits return the line to idle.

In the common **8N1** format (1 start, 8 data, no parity, 1 stop), each byte occupies 10 bits, imposing 20% framing overhead. At 9600 baud, one bit lasts:

$$
T_{\text{bit}} = \frac{1}{9600} \approx 104.17\ \mu\text{s}
$$

$$
T_{\text{frame}} = 10 \times 104.17\ \mu\text{s} \approx 1.042\ \text{ms} \implies \text{Throughput} = \frac{9600}{10} = 960\ \text{bytes/s}
$$

:::caution[Common mistake]
Equating baud rate divided by 8 with payload throughput. At 9600 baud with 8N1, effective speed is **960 bytes/s**, not 1200 bytes/s, because start and stop bits consume 2 of every 10 bits.
:::

## Universal Serial Bus (USB)

USB replaces legacy point-to-point ports with a **tiered-star, host-centric** topology. One host controller (root hub) initiates all transfers, so peripherals cannot message each other directly. External hubs branch up to **7 tiers** deep (including the root hub and end devices) and support up to **127** addressed devices (address `0` is reserved during enumeration).

### Differential signaling and NRZI encoding

USB 1.1 and 2.0 carry `+5 V` (`VBUS`), `GND`, and a twisted pair labeled **`D+`** and **`D−`**. Receivers read $V_{D+} - V_{D-}$, rejecting common-mode noise equally induced on both wires.

Data uses **NRZI** encoding: logic `0` toggles the line, while logic `1` holds it steady. To prevent clock drift during long runs of `1`s, **bit stuffing** inserts a `0` after six consecutive `1`s. USB 3.x retains `D+`/`D−` for compatibility and adds SuperSpeed differential pairs using 8b/10b (Gen 1) or 128b/132b (Gen 2) encoding.

### USB transfer types

USB defines four transfer modes to share one bus across different peripherals.

| Transfer type | Typical devices | Timing and reliability |
|---|---|---|
| Control | Enumeration, device setup | Guaranteed delivery with error checking |
| Bulk | Flash drives, printers | Uses spare bandwidth; retransmits on error |
| Interrupt | Keyboards, mice | Small packets polled at bounded latency |
| Isochronous | Audio, live video | Guaranteed bandwidth; no retransmission on error |

### USB version speeds

Each USB generation increases maximum signaling speed across its physical lanes.

| Version | Marketing name | Max signaling rate |
|---|---|---|
| USB 1.1 | Low / Full Speed | 1.5 Mbps / 12 Mbps |
| USB 2.0 | High Speed | 480 Mbps |
| USB 3.0 / 3.2 Gen 1 | SuperSpeed | 5 Gbps |
| USB 3.1 / 3.2 Gen 2 | SuperSpeed+ | 10 Gbps |
| USB 3.2 Gen 2×2 | SuperSpeed+ (dual-lane) | 20 Gbps |

## RS-232 vs. USB comparison

The table below summarizes the exam-relevant differences between both standards.

| Feature | RS-232 | USB |
|---|---|---|
| Topology | Point-to-point (1 to 1) | Tiered star (≤ 127 devices) |
| Max speed | Typically ≤ 115.2 kbps | 1.5 Mbps to 20 Gbps |
| Cable distance | ~15 m (2500 pF limit) | 3–5 m passive |
| Voltage levels | ±5 V to ±15 V (driver) | 3.3 V (LS/FS), 0.4 V (HS); +5 V `VBUS` |
| Signaling | Single-ended, inverted | Differential (`D+`/`D−`), NRZI |
| Connectors | DB-9, DB-25 | Type-A, Type-B, Micro, Type-C |
| Plug-and-play | No; no bus power | Yes; hot-pluggable with power |
