---
title: "Modes of I/O Transfer, Priority Interrupt, and I/O Processor"
description: "Explains programmed I/O, interrupt-initiated I/O, DMA overview, priority interrupt hardware, and Input-Output Processor (IOP) communication."
---

Peripherals operate orders of magnitude slower than the CPU, so direct word-by-word transfer without coordination wastes processor cycles. Systems handle CPU–peripheral data movement through three transfer modes, extending the basic interrupt flow covered in [Input-Output Configuration and Interrupt Cycle](../../unit-2/input-output-and-interrupt/).

:::note[Definition]
A **priority interrupt** is a system that establishes priority over competing interrupt sources so the highest-priority pending device is serviced first, and can preempt a lower-priority service routine.
:::

## Modes of data transfer

Transfer modes trade hardware complexity against the CPU time spent waiting for slow devices. Choosing a mode depends on peripheral speed, transfer block size, and how urgently the device needs attention.

- **Programmed I/O (polling):** After issuing a command, the CPU loops continuously reading the interface status flag until the device is ready, then moves one word through the accumulator. Every polling iteration stalls useful program execution.
- **Interrupt-initiated I/O:** The interface monitors device readiness and asserts an interrupt line only when data can move. The CPU executes other code meanwhile, then saves `PC`, runs an interrupt-service routine (ISR) to transfer the data, and resumes.
- **Direct Memory Access (DMA):** A dedicated controller takes over the system buses and transfers blocks directly between main memory and fast peripherals with CPU involvement only at setup and completion. Transfer modes and the 8257 controller are detailed in [Direct Memory Access (DMA) and Intel 8257 Controller](../dma-and-intel-8257/).

| Feature | Programmed I/O | Interrupt-initiated I/O | DMA |
|---|---|---|---|
| CPU involvement | Continuous loop | Only during ISR | Setup and completion |
| Idle CPU cycles | Very high | Low | Minimal |
| Hardware cost | Lowest | Moderate | Highest |
| Typical use | Slow, low-rate devices | Keyboards, timers | Disks, high-speed blocks |

## Priority interrupt systems

When multiple devices raise interrupt requests together, the system must pick one source deterministically and decide whether a higher-priority device may interrupt an active ISR. Three standard schemes resolve this contention.

- **Software polling:** One shared interrupt line routes the CPU to a common service routine that tests each device's flag bit sequentially from highest to lowest priority. Hardware cost is minimal, but response time grows linearly with device count.
- **Daisy-chaining priority:** All devices share one request line (`INT`) and are wired serially along an acknowledge line (`INTA`). The device closest to the CPU has the highest priority: it receives Priority In (`PI = 1`), and if requesting (`RF = 1`), holds Priority Out (`PO = 0`) to block downstream devices while placing its vector address (`VAD`) on the data bus.
- **Parallel priority interrupt:** Dedicated hardware stores pending requests in an **interrupt register**, ANDs each bit with a **mask register** controlled by software, and feeds the result to a **priority encoder**. The encoder outputs the highest-priority unmasked index as the vector address plus an interrupt status bit (`IST`); a practical IC version appears in [8085 Basic Interfacing and Intel 8259A PIC](../8085-interfacing-and-8259a-pic/).

```mermaid
flowchart LR
  CPU["CPU (INT / INTA)"] -->|"INTA to PI"| D1["Device 1 (High)"]
  D1 -->|"PO to PI"| D2["Device 2 (Mid)"]
  D2 -->|"PO to PI"| D3["Device 3 (Low)"]
  D1 -.->|"VAD"| BUS["Data Bus"]
  D2 -.->|"VAD"| BUS
  D3 -.->|"VAD"| BUS
```

### Worked example: 4-input parallel priority encoder

A parallel priority interrupt controller assigns $I_0$ (disk, highest priority) through $I_3$ (keyboard, lowest). Its priority encoder follows:

$$x = I_0' I_1', \qquad y = I_0' I_1 + I_0' I_2', \qquad IST = I_0 + I_1 + I_2 + I_3$$

Suppose disk ($I_0$) and reader ($I_2$) are idle, while printer ($I_1$) and keyboard ($I_3$) both request service, giving raw interrupt bits $(I_0, I_1, I_2, I_3) = (0, 1, 0, 1)$.

**Step 1.** With mask bits $(M_0, M_1, M_2, M_3) = (1, 1, 1, 1)$ (all unmasked), ANDing yields $(0, 1, 0, 1)$: $x = 0$, $y = 1$, and $IST = 1$. The CPU selects vector offset `01` (printer).

**Step 2.** If software masks the printer with $(M_0, M_1, M_2, M_3) = (1, 0, 1, 1)$, ANDing leaves $(0, 0, 0, 1)$: $x = 1$, $y = 1$, and $IST = 1$. Now vector offset `11` (keyboard) is serviced.

## Input-Output Processor (IOP)

An **Input-Output Processor (IOP)** (or I/O channel) is a specialized processor with its own instruction set and local control unit that manages multiple peripherals independently while sharing main memory with the CPU. It offloads entire I/O operations—including buffering, error checking, and code conversion—so the CPU acts only as a supervisor.

```mermaid
flowchart LR
  CPU["CPU"] -->|"1. Test & Start I/O"| IOP["IOP (Channel)"]
  IOP -->|"2. Fetch channel program"| MEM["Main Memory"]
  IOP <-->|"3. Data transfer"| DEV["Peripherals"]
  IOP -->|"4. Status word"| MEM
  IOP -.->|"5. Interrupt"| CPU
```

The CPU and IOP coordinate through a fixed handshake sequence:

1. **Test and initiate:** The CPU sends an instruction to test IOP availability; if idle, it sends a `Start I/O` command pointing to a **channel program** in main memory.
2. **Fetch channel program:** The IOP reads channel commands specifying the device code, memory buffer address, word count, and transfer direction.
3. **Autonomous execution:** The IOP moves data directly between peripherals and memory, handling formatting and retries without occupying the CPU.
4. **Completion interrupt:** After finishing the channel program or hitting an error, the IOP writes a status word to memory and raises a single interrupt.
5. **Status verification:** The CPU inspects the status word to confirm success before scheduling subsequent work.

| Feature | DMA controller | Input-Output Processor |
|---|---|---|
| Intelligence | Fixed transfer logic | Executes channel programs |
| Operations | Raw word/block moves | Transfer, buffering, checks |
| Devices | Usually one fast device | Multiple varied devices |
| Hardware cost | Moderate | High |

:::caution[Common mistake]
Reversing daisy-chain direction or equating DMA with an IOP costs easy exam marks. In a daisy chain, the device **closest** to the CPU's `INTA` pin has the highest priority and drives `PO = 0` when requesting. Unlike a DMA controller, an IOP fetches and executes its own channel instructions from memory.
:::
