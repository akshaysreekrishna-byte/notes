---
title: "Computer Function, Components, and Bus Interconnections"
description: "Top-level computer components, fetch-execute function, bus lines, single vs. multiple-bus hierarchies, timing, and arbitration."
---

A computer operates by exchanging instructions, data, and control signals among its processor, main memory, and input/output (I/O) modules. Dedicated point-to-point wires do not scale, so most computers link these modules through shared pathways called **buses**.

:::note[Definition]
A **system bus** is a shared transmission medium of parallel signal lines linking the CPU, main memory, and I/O modules. Only one device may transmit successfully on a bus at any instant.
:::

## Top-level components and fetch-execute function

Under the von Neumann model, three modules perform all computation and communication. Internal CPU registers include `PC`, `IR`, `MAR`, and `MBR`; I/O modules use `I/O AR` and `I/O BR`.

- **CPU:** fetches, decodes, and executes instructions, runs ALU operations, and issues system control signals.
- **Main memory:** holds instructions and data in sequentially numbered locations, transferring one word per read or write command.
- **I/O module:** links internal buses to external peripherals, adapting signal formats and buffering speed differences.

Execution repeats a two-phase **instruction cycle**: the **fetch cycle** loads the instruction at `PC` into `IR` and increments `PC`, while the **execute cycle** decodes the opcode and acts on it. When interrupts are enabled, the CPU checks for pending requests after each execute cycle. For Basic Computer RTL, see [Timing and Control Unit and the Instruction Cycle](../../unit-2/timing-control-and-instruction-cycle/).

## Interconnection structures and transfer paths

An interconnection structure must support four transfer paths: **memory-to-processor** reads, **processor-to-memory** writes, **I/O-to-or-from-processor** transfers, and **I/O-to-or-from-memory** block transfers via Direct Memory Access (DMA).

```mermaid
flowchart LR
  CPU["CPU"] <-->|"Data"| BUS["System Bus"]
  MEM["Main Memory"] <-->|"Data"| BUS
  IO["I/O Module"] <-->|"Data"| BUS
  CPU -->|"Address, Control"| BUS
  BUS -->|"Read / Write"| MEM
  BUS <-->|"Control / IRQ"| IO
```

Memory accepts addresses and read/write commands; I/O modules also raise interrupt requests ([Modes of I/O Transfer, Priority Interrupt, and I/O Processor](../../unit-4/io-modes-of-transfer-and-priority-interrupt/)); and DMA transfers bypass the CPU ([Direct Memory Access (DMA) and Intel 8257 Controller](../../unit-4/dma-and-intel-8257/)).

## Bus structure and width calculations

A system bus splits its lines into three groups. Register-level MUX and tri-state common bus circuits are covered in [Register Transfer Language, Bus, and Memory Transfers](../register-transfer-language-and-transfers/).

| Bus group | Direction | Signals carried | Effect on system |
|---|---|---|---|
| Data bus | Bidirectional | Instructions and data | Width sets bits per transfer |
| Address bus | Unidirectional | Memory or I/O address | Width $k$ sets $2^k$ locations |
| Control bus | Mixed | Read, write, ACK, IRQ, clock, reset | Coordinates timing and ownership |

Wider data lines move more bytes per cycle, whereas wider address lines enlarge addressable memory. Control lines prevent collisions with commands: Memory read/write, I/O read/write, Transfer ACK, Bus request/grant, Interrupt request/ACK, Clock, and Reset.

### Worked example: address space and bus bandwidth

A byte-addressable computer has a 32-bit address bus and a 32-bit data bus running synchronously at 100 MHz (one transfer per cycle). Find maximum addressable memory and peak bandwidth, then compare with a 64-bit data bus.

**Step 1.** Addressable memory depends only on address width ($k = 32$):

$$
\text{Addressable memory} = 2^{32}\text{ bytes} = 4\text{ GiB}
$$

**Step 2.** A 32-bit data bus transfers $32 / 8 = 4\text{ bytes}$ per cycle:

$$
\text{Bandwidth}_{32} = 4\text{ bytes} \times 100 \times 10^6\text{ s}^{-1} = 400\text{ MB/s}
$$

**Step 3.** Doubling data width to 64 bits ($8\text{ bytes/transfer}$) keeps memory at 4 GiB and doubles bandwidth:

$$
\text{Bandwidth}_{64} = 8\text{ bytes} \times 100 \times 10^6\text{ s}^{-1} = 800\text{ MB/s}
$$

## Single-bus versus multiple-bus hierarchy

A single shared bus degrades as devices multiply: longer lines raise propagation delay, combined traffic exceeds capacity, and fast memory stalls behind slow peripherals. Modern computers isolate speeds with a **multiple-bus hierarchy** joined by bridges.

| Feature | Single-bus | Multiple-bus |
|---|---|---|
| Cost | Low; one shared bus | Higher; needs bus bridges |
| Speed matching | Slow devices stall fast ones | Speed tiers stay isolated |
| Contention | High with more devices | Lower; local transfers overlap |
| Layers | One system bus | Processor, system, expansion |

In a three-tier layout, the **processor (local) bus** links the CPU to cache and main memory at top speed. The **system bus** connects the memory controller to fast devices such as graphics and network adapters. The **expansion bus** attaches slower peripherals (keyboards, serial ports, storage controllers) through a buffering bridge.

## Bus timing and arbitration

Bus transfers need a timing protocol to mark valid data and an arbitration scheme so two masters never drive the bus together.

| Timing | Clock | Coordination | Best for |
|---|---|---|---|
| Synchronous | Shared clock | Fixed bus-cycle slots | Similar high-speed devices |
| Asynchronous | No shared clock | Request/ACK handshake | Mixed-speed devices |

**Synchronous timing** aligns events to clock edges—simple and fast, though slow devices force wait states. **Asynchronous timing** triggers each step from a partner's acknowledgment, handling wide speed gaps with extra control logic.

When multiple modules act as **bus master** (CPU or DMA controller), **centralized arbitration** assigns control through one arbiter using daisy-chaining, polling, or independent requests. **Distributed arbitration** omits the central arbiter; modules run shared access logic to elect the next master.

:::caution[Common mistake]
Do not swap address-bus and data-bus width in numericals. **Address width** $k$ fixes *how many* locations exist ($2^k$); **data width** fixes *how many bits* transfer per cycle.
:::
