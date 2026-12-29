---
title: "8085 Instruction Set and Addressing Modes"
description: "How Intel 8085 instructions are classified by byte length and function, which flags they affect, and how the five addressing modes locate operands."
---

Every Intel 8085 operation uses one of 74 instruction types (246 opcodes). Building on [Instruction Formats and Addressing Modes](../../unit-3/instruction-formats-and-addressing-modes/), the 8085 adapts encoding and addressing to its 8-bit data bus and 16-bit address bus. Complete assembly programs and subroutines appear in [8085 Programming Techniques and Additional Instructions](../8085-programming-techniques/).

:::note[Definition]
An **instruction** has two parts: the **opcode** (operation to perform) and the **operand** (data, register, or address used).
:::

## Classification by byte length

Because memory holds 8 bits per address, 8085 instructions occupy one, two, or three consecutive bytes. Longer instructions need more fetch cycles, as shown in [8085 Internal Operations, Instructions, and Timings](../8085-internal-operations-and-timings/).

| Length | Memory layout | Example | Machine code |
|---|---|---|---|
| **1-byte** | Opcode and operand combined | `ADD B` | `80H` |
| **2-byte** | Opcode, then 8-bit data or port | `MVI C, 02H` | `0EH`, `02H` |
| **3-byte** | Opcode, then 16-bit address or data | `LDA 2050H` | `3AH`, `50H`, `20H` |

In 3-byte instructions, 16-bit values use **little-endian** order: the low-order byte sits at the lower address and the high-order byte follows. At `2000H`, `LDA 2050H` stores `3AH` at `2000H`, `50H` at `2001H`, and `20H` at `2002H`.

## Functional instruction groups

Ramesh Gaonkar divides 8085 instructions into five groups. Tracking how each group affects the five flags (`S`, `Z`, `AC`, `P`, `CY`) from [Introduction to Microprocessors and 8085 Architecture](../microprocessors-microcontrollers-and-8085-architecture/) is vital for conditional branching.

| Group | Operation | Examples | Flags affected |
|---|---|---|---|
| **Data transfer** | Copies data without altering source | `MOV`, `LDA`, `LXI` | None |
| **Arithmetic** | Adds, subtracts, increments, decrements | `ADD`, `SUB`, `INR`, `DAD` | Varies |
| **Logical** | Bitwise logic, compare, rotate, complement | `ANA`, `ORA`, `CMP`, `RLC` | Varies |
| **Branching** | Alters execution flow via `PC` | `JMP`, `JZ`, `CALL`, `RET` | None |
| **Stack, I/O, control** | Stack, ports, interrupts, CPU state | `PUSH`, `IN`, `EI`, `HLT` | None (except `POP PSW`) |

### Key instructions and flag rules

Below, `r`, `r1`, `r2` are 8-bit registers or `M`, `rp` is a register pair (`BC`, `DE`, `HL`, `SP`), `data` is 8-bit, and `addr` is 16-bit.

| Syntax | Operation | Flags affected |
|---|---|---|
| `MOV r1, r2` | Copies `r2` into `r1` | None |
| `MVI r, data` | Loads 8-bit immediate into `r` | None |
| `LDA addr` | Loads `A` from memory `addr` | None |
| `LXI rp, data16` | Loads 16-bit value into `rp` | None |
| `ADD r` / `ADI data` | Adds operand to `A` | All five |
| `INR r` / `DCR r` | Increments or decrements `r` by 1 | `S`, `Z`, `AC`, `P` (`CY` unchanged) |
| `INX rp` / `DCX rp` | Increments or decrements `rp` by 1 | None |
| `DAD rp` | Adds `rp` to `HL` | `CY` only |
| `ANA r` / `ANI data` | Bitwise AND with `A` | `S`, `Z`, `P`; `AC = 1`, `CY = 0` |
| `ORA r` / `XRA r` | Bitwise OR or XOR with `A` | `S`, `Z`, `P`; `AC = 0`, `CY = 0` |
| `CMP r` / `CPI data` | Computes `A - operand`, keeps `A` | All five |
| `RLC` / `RRC` | Rotates `A`; copies end bit to `CY` | `CY` only |
| `RAL` / `RAR` | Rotates `A` through `CY` | `CY` only |
| `CMA` | 1's complement of `A` | None |
| `JMP addr` / `JZ addr` | Jumps to `addr` (always / if `Z = 1`) | None |
| `PUSH rp` / `POP PSW` | Saves `rp`; restores `A` and flags | `POP PSW` restores all five |

:::caution[Common mistake]
Do not treat `INR`/`DCR` like `ADI 01H`/`SUI 01H`. `INR` and `DCR` leave `CY` unchanged even on `FFH` to `00H` rollover. Likewise, `INX` and `DCX` affect no flags, so `JZ` cannot test a 16-bit counter directly after `DCX`.
:::

## The five addressing modes

An **addressing mode** specifies how the 8085 locates an operand. The five modes balance instruction size against flexibility.

| Mode | Where the operand resides | Example |
|---|---|---|
| **Immediate** | Bytes following the opcode | `MVI B, 45H`, `LXI H, 2050H` |
| **Register** | Inside a general-purpose register | `MOV A, B`, `ADD C` |
| **Direct** | At the address inside the instruction | `LDA 2050H`, `IN 01H` |
| **Register indirect** | At the address inside a register pair | `MOV A, M`, `LDAX B` |
| **Implied** | Fixed by the opcode (usually `A`) | `CMA`, `RLC`, `STC` |

In register indirect mode, `M` always denotes `M[HL]`. By contrast, `LDAX` and `STAX` point with `BC` or `DE` and transfer only with `A`.

## Worked trace: decoding and flags

Assume `M[2050H] = 00H`, `B = FFH`, and `CY = 0`. Trace this snippet starting at `2000H`.

```asm title="decode-trace.asm"
2000H: LDA 2050H     ; 3AH 50H 20H
2003H: ADD B         ; 80H
2004H: INR B         ; 04H
2005H: MVI C, 02H    ; 0EH 02H
```

1. **`LDA 2050H` (3 bytes, Direct):** Little-endian bytes `50H`, `20H` follow `3AH`; `A` becomes `00H` and flags stay unchanged.
2. **`ADD B` (1 byte, Register):** Computes `00H + FFH = FFH` in `A`. Flags: `S = 1`, `Z = 0`, `AC = 0`, `P = 1` (eight 1-bits), `CY = 0`.
3. **`INR B` (1 byte, Register):** Wraps `B` from `FFH` to `00H`. Flags: `S = 0`, `Z = 1`, `AC = 1` (lower-nibble carry), `P = 1`, while `CY` remains `0`.
4. **`MVI C, 02H` (2 bytes, Immediate):** Loads `02H` into `C`; flags unchanged. Next fetch is `2007H`.
