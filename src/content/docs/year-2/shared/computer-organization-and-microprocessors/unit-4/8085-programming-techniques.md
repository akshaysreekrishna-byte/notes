---
title: "8085 Programming Techniques and Additional Instructions"
description: "Structured 8085 programming, 16-bit and special instructions, stack and subroutines, worked assembly programs, and software delay calculations."
---

Once you know the [8085 instruction set and addressing modes](../8085-instructions-and-addressing-modes/), real programs repeat operations across arrays, compute on 16-bit addresses, and reuse code cleanly. Counters, pointers, and subroutines keep 8085 routines compact instead of duplicating instructions per byte.

:::note[Definition]
**Structured 8085 programming** builds assembly tasks from **initialization**, **indexing**, **looping with a counter**, and **modularity via subroutines** so one short sequence handles any data size.
:::

## Structured programming techniques

Multi-byte 8085 routines separate setup, body, pointer update, and exit check to prevent off-by-one bugs and keep timing predictable.

- **Looping:** repeats instructions until a flag changes, using jumps such as `JNZ` or `JNC`.
- **Counting:** tracks iterations in a register (`B`, `C`, or a pair) updated with `DCR` or `DCX`.
- **Indexing:** holds a memory address in `HL`, `DE`, or `BC` and moves it with `INX` or `DCX` across arrays.
- **Modularity:** isolates reusable tasks in subroutines invoked with `CALL` and exited with `RET`.

```mermaid
flowchart LR
  Init["Set counter & pointer"] --> Body["Process byte"]
  Body --> Upd["Update pointer & count"]
  Upd --> Chk(["Zero?"])
  Chk -- "No" --> Body
  Chk -- "Yes" --> End["Store & halt"]
```

## Additional 16-bit and special instructions

Nine dedicated instructions simplify 16-bit addressing, packed BCD addition, and stack manipulation compared to 8-bit operations.

| Instruction | Bytes / T | Operation | Flags |
|---|---|---|---|
| `LXI rp, d16` | 3 / 10 | Load 16-bit data into `BC`, `DE`, `HL`, or `SP` | None |
| `LHLD addr` | 3 / 16 | `L <- M[addr]`, `H <- M[addr+1]` | None |
| `SHLD addr` | 3 / 16 | `M[addr] <- L`, `M[addr+1] <- H` | None |
| `DAD rp` | 1 / 10 | `HL <- HL + rp` | `CY` only |
| `XCHG` | 1 / 4 | Exchange `HL` with `DE` | None |
| `DAA` | 1 / 4 | Adjust sum in `A` to BCD (`+06H` if low > 9 or `AC=1`; `+60H` if high > 9 or `CY=1`) | All five |
| `PCHL` | 1 / 6 | `PC <- HL` (computed jump) | None |
| `SPHL` | 1 / 6 | `SP <- HL` | None |
| `XTHL` | 1 / 16 | Exchange `L` with `M[SP]`, `H` with `M[SP+1]` | None |

`LHLD` and `SHLD` use little-endian order: the low byte `L` sits at the lower address. Place `DAA` immediately after binary addition before another instruction modifies `AC` or `CY`.

## Stack, subroutines, and conditional calls

The **stack** is a LIFO area in RAM tracked by the 16-bit stack pointer (`SP`). It grows downward: pushing decrements `SP` before writing, and popping reads before incrementing `SP`.

| Instruction | T-states | Action |
|---|---|---|
| `PUSH rp` | 12 | `SP <- SP-1`, store high; `SP <- SP-1`, store low |
| `POP rp` | 10 | Load low, `SP <- SP+1`; load high, `SP <- SP+1` |
| `CALL addr` | 18 | Push return `PC`, load `PC <- addr` |
| `RET` | 10 | Pop return address into `PC` |
| Conditional `CALL` | 9 / 18 | `CC`, `CNC`, `CZ`, `CNZ`, `CP`, `CM`, `CPE`, `CPO` (false / true) |
| Conditional `RET` | 6 / 12 | `RC`, `RNC`, `RZ`, `RNZ`, `RP`, `RM`, `RPE`, `RPO` (false / true) |

Initialize `SP` with `LXI SP, addr` at high RAM so stack growth never overwrites code. Save modified registers with `PUSH` on entry and restore them with `POP` in **reverse order** before `RET`.

## Worked 8085 assembly programs

These three routines combine looping, counting, indexing, and 16-bit operations. All addresses use trailing `H`.

### Block data transfer

Copy ten (`0AH`) bytes from `2050H` to `3050H` using `HL` and `DE` as separate pointers.

```asm title="block_transfer.asm"
        MVI C, 0AH      ; Count = 10
        LXI H, 2050H    ; Source
        LXI D, 3050H    ; Destination
LOOP:   MOV A, M        ; Read byte
        STAX D          ; Write byte
        INX H
        INX D
        DCR C
        JNZ LOOP        ; Repeat until C=0
        HLT
```

### 16-bit addition

Add little-endian operands at `2050H` and `2052H`; store the sum at `2054H` and carry at `2056H`. `MVI A, 00H` preserves `CY` so `ADC A` captures it.

```asm title="add_16bit.asm"
        LHLD 2050H      ; First operand
        XCHG
        LHLD 2052H      ; Second operand
        DAD D           ; HL <- HL + DE
        SHLD 2054H      ; Store sum
        MVI A, 00H
        ADC A           ; A <- CY
        STA 2056H       ; Store carry
        HLT
```

### Largest element in an array

Read count $N \ge 1$ from `2050H`, scan bytes from `2051H`, and save the maximum at `2060H`. `CMP M` sets `CY = 1` when `A < M[HL]` without changing `A`.

```asm title="find_largest.asm"
        LXI H, 2050H
        MOV C, M        ; C <- N
        INX H
        MOV A, M        ; Initial max
        DCR C
        JZ DONE         ; Exit if N=1
NEXT:   INX H
        CMP M           ; Compare A vs M[HL]
        JNC SKIP        ; Keep A if A >= M
        MOV A, M        ; Update max
SKIP:   DCR C
        JNZ NEXT
DONE:   STA 2060H
        HLT
```

## Software time-delay loop calculations

A calibrated loop generates fixed delays by wasting known T-states (see [8085 internal operations and timings](../8085-internal-operations-and-timings/)). On an 8085 at $f_{\text{clk}} = 2\text{ MHz}$ ($T = 0.5\text{ }\mu\text{s}$), target $1\text{ ms}$:

```asm title="delay_1ms.asm"
DELAY:  MVI C, 8EH      ; 7T (N = 142)
WAIT:   DCR C           ; 4T
        JNZ WAIT        ; 10T taken, 7T exit
        RET             ; 10T
```

Count `MVI` and `RET` once, taken passes $N - 1$ times, and the exit pass once:

$$
\begin{aligned}
T_{\text{loop}} &= (N - 1)(4 + 10) + (4 + 7) = 14N - 3 \\
T_{\text{total}} &= 7 + (14N - 3) + 10 = 14N + 14 \\
14N + 14 &= \frac{1\text{ ms}}{0.5\text{ }\mu\text{s}} = 2000 \implies N \approx 141.86 \to 142 = \text{8EH} \\
t_{\text{delay}} &= (14 \times 142 + 14) \times 0.5\text{ }\mu\text{s} = 1001\text{ }\mu\text{s}
\end{aligned}
$$

Including `CALL DELAY` (`18 T`) gives $1.010\text{ ms}$. For longer delays, nest counters or decrement a pair with `DCX` followed by `MOV A, B` and `ORA C` to detect `0000H`.

:::caution[Common mistake]
`INX` and `DCX` **affect no flags**, so `DCX B` followed directly by `JNZ` fails—combine the bytes with `MOV A, B` and `ORA C` first. Also, the final `JNZ` exit takes **7 T-states**, not 10 T-states.
:::
