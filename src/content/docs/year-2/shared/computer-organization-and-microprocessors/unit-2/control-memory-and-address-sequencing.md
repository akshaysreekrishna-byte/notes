---
title: "Control Memory and Address Sequencing"
description: "Microprogrammed control concepts, microinstruction formats, address sequencing capabilities, and next-address selection hardware."
---

A digital computer performs every instruction as a sequence of elementary register transfers. In a [hardwired control unit](../timing-control-and-instruction-cycle/), fixed logic gates generate those control signals directly, so changing an instruction requires rewiring hardware. A **microprogrammed control unit** replaces those gates with control words stored in a small, fast memory, turning control-unit design into a structured programming task.

:::note[Definition]
**Control memory** is a dedicated memory inside the control unit that stores binary **control words** (microinstructions) defining the microoperations executed during each clock cycle.
:::

## Core microprogramming concepts

Understanding microprogrammed control requires separating four layered concepts—from a single clock-pulse signal up to a stored routine—and the two registers that step through control memory.

- **Microoperation:** an elementary operation performed on data stored in CPU registers during a single clock pulse, such as $DR \leftarrow M[AR]$ or $PC \leftarrow PC + 1$.
- **Control word:** a binary string of `1`s and `0`s whose bits activate or deactivate specific microoperations in the processor datapath.
- **Microinstruction:** one word fetched from control memory, containing a control word for the datapath together with bits that determine the next microinstruction address.
- **Microprogram:** an ordered sequence of microinstructions implementing a complete machine-level operation such as instruction fetch or addition; it is also called **firmware**.
- **Control memory (ROM/WCS):** stores the microprogram using read-only memory (**ROM**) when the instruction set is fixed, or a **Writable Control Store (WCS)**—fast RAM—when designers need to update or extend instructions dynamically.
- **Control Address Register (CAR):** holds the address of the microinstruction to be read from control memory, playing the same role for control memory that `PC` plays for main memory.
- **Control Data Register (CDR):** latches the microinstruction read from control memory (also called a **pipeline register**), allowing next-address logic to compute the following address while the current control word executes.

## Horizontal vs. vertical microinstructions

Microinstruction formats differ in how tightly they encode control signals. Choosing a format trades control-memory size and decoder hardware against execution speed and parallelism.

| Attribute | Horizontal | Vertical |
|---|---|---|
| Signal encoding | Unencoded; one bit per signal | Encoded into compact fields |
| Word length | Wide | Narrow |
| Decoding logic | Minimal or none | External decoders required |
| Parallelism | High; many simultaneous ops | Low; mutually exclusive ops |
| Control memory | Larger | Smaller |
| Execution speed | Faster (no decode delay) | Slower (extra decode delay) |

In a **horizontal** microinstruction, each bit directly drives one control line, so unrelated microoperations run together in one cycle. In a **vertical** microinstruction, mutually exclusive operations share a short binary field that a decoder expands, shrinking control memory at the cost of extra gate delay and reduced parallelism. Most practical designs use a compromise with several small encoded fields.

## Address sequencing capabilities

Each microinstruction specifies both *what* to execute and *where* to go next. A general-purpose microprogram sequencer must provide four address-sequencing capabilities:

1. **Incrementing CAR:** advances sequentially to the next word in control memory ($CAR \leftarrow CAR + 1$) for straight-line microroutines.
2. **Branching:** transfers control to a target address stored in the microinstruction—either unconditionally or conditionally based on processor status bits such as sign, zero, carry, or the indirect bit `I`.
3. **Opcode mapping:** transforms the machine instruction's opcode bits (from `IR`) into the starting control-memory address of the microprogram routine that executes that instruction.
4. **Subroutine call and return:** saves the return address ($CAR + 1$) in the **Subroutine Register (SBR)** before jumping to a shared microroutine (such as effective-address calculation), then reloads `CAR` from `SBR` to return.

### Worked example: opcode-to-address mapping

Suppose a control unit has a 128-word control memory (7-bit addresses) and receives a 4-bit opcode `1011` from `IR`. Following Mano's mapping rule, place `0` in the most significant bit and `00` in the two least significant bits (`0 xxxx 00`).

**Step 1.** Insert the 4-bit opcode `1011` into the middle positions to obtain `0101100`.

**Step 2.** Convert `0101100` to decimal: $32 + 8 + 4 = 44$.

**Answer:** the routine starts at control-memory address `44`, with four consecutive words (`44`–`47`) reserved before it must branch back to the fetch routine.

## Selection of address for control memory

Address-selection hardware chooses the next value loaded into `CAR` on every clock pulse. A **multiplexer (MUX)** sits directly in front of `CAR` and picks one of four candidate addresses: the incremented address from the incrementer, the branch address field from the microinstruction, the mapped starting address from mapping logic, or the return address stored in `SBR`.

```mermaid
flowchart LR
    MAP["Mapping logic"] --> MUX["Address MUX"]
    AD["Branch address"] --> MUX
    INC["Incrementer"] --> MUX
    SBR["SBR"] --> MUX
    STAT["Status bits"] --> BL["Branch logic"]
    BL --> MUX
    MUX --> CAR["CAR"]
    CAR --> INC
    INC --> SBR
    CAR --> CM["Control memory"]
    CM --> CDR["CDR"]
```

**Branch logic** drives the MUX select inputs and the `SBR` load line. It inspects the branch-type control bits alongside the selected **status bit** (chosen from CPU flags such as carry, sign, zero, or `I`). If the tested condition is true, the MUX selects the branch address; otherwise, it selects the incremented `CAR`. A subroutine call also loads $CAR + 1$ into `SBR` while loading the target address into `CAR`.

:::caution[Common mistake]
Do not confuse `CAR` and `CDR` with main-memory registers `AR` and `DR`, or assume `SBR` supports arbitrary nested calls. `CAR` and `CDR` address only **control memory**, and a single `SBR` allows only one level of subroutine nesting; deeper nesting requires a hardware stack.
:::

For the complete 20-bit microinstruction layout, symbolic and binary routines, and full sequencer input-logic design, continue to [Microprogram Example and Control Unit Design](../microprogram-example-and-control-unit-design/).
