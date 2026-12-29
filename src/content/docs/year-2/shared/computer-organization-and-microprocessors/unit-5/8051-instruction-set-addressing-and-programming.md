---
title: "8051 Instruction Set, Addressing Modes, and Programming"
description: "Addressing modes, instruction groups, and worked assembly routines for the Intel 8051 microcontroller."
---

The Intel 8051 is an 8-bit Harvard microcontroller with separate program (ROM) and data (RAM) spaces, plus a dedicated Boolean processor for single-bit operations. Unlike the [8085 instruction set](../../unit-4/8085-instructions-and-addressing-modes/), 8051 instructions distinguish internal RAM, external RAM, and code ROM explicitly. Building on the register layout from [8051 microcontroller architecture](../8051-microcontroller-architecture/) and [general CPU addressing modes](../../unit-3/instruction-formats-and-addressing-modes/), this page covers how 8051 instructions locate operands, group operations, and implement core assembly routines.

## Addressing modes

Every 8051 instruction specifies its operand using one of five core addressing modes. Choosing the right mode controls code size, cycle count, and which physical memory space the CPU accesses.

| Mode | Operand form | Space accessed | Example | Effect |
|---|---|---|---|---|
| Immediate | `#data` | Code ROM literal | `MOV A, #25H` | Loads constant `25H` into `A` |
| Register | `Rn` (`R0`–`R7`), `A` | Active register bank | `ADD A, R3` | Adds bank register `R3` to `A` |
| Direct | `addr` (00H–FFH) | Internal RAM / SFR | `MOV 40H, A` | Stores `A` at internal address `40H` |
| Register indirect | `@R0`, `@R1` | Internal RAM (00H–FFH) | `MOV A, @R0` | Reads byte whose address is in `R0` |
| Indexed | `@A+DPTR`, `@A+PC` | Code ROM only | `MOVC A, @A+DPTR` | Reads lookup byte from program memory |

Immediate constants always carry the `#` prefix, and direct addresses cover both the 128-byte internal RAM (`00H`–`7FH`) and Special Function Registers (`80H`–`FFH`). Register indirect mode works only with `R0` and `R1` for internal RAM, while external RAM transfers use `MOVX` with `@R0`, `@R1` (8-bit address) or `@DPTR` (16-bit address).

## Instruction set groups

The 8051 instruction set contains 255 valid opcodes (one unused byte, `A5H`) organized into five functional groups. Each group targets specific registers, flags, or memory spaces.

| Group | Core mnemonics | Key detail |
|---|---|---|
| Data transfer | `MOV`, `MOVC`, `MOVX`, `PUSH`, `POP`, `XCH` | `MOVC` reads ROM; `MOVX` accesses external RAM |
| Arithmetic | `ADD`, `ADDC`, `SUBB`, `INC`, `DEC`, `MUL AB`, `DIV AB`, `DA A` | `MUL`/`DIV` take 4 machine cycles; `SUBB` subtracts borrow `CY` |
| Logical | `ANL`, `ORL`, `XRL`, `CPL`, `CLR`, `RL`, `RLC`, `RR`, `RRC`, `SWAP` | `SWAP A` exchanges upper and lower nibbles |
| Boolean (bit) | `SETB`, `CLR`, `CPL`, `JB`, `JNB`, `JBC`, `MOV C, bit` | Operates on carry `C` and bit-addressable RAM/SFR bits |
| Branching | `SJMP`, `LJMP`, `AJMP`, `ACALL`, `LCALL`, `RET`, `DJNZ`, `CJNE` | Controls jumps, subroutines, and counted loops |

Four branching and bit-level behaviors appear frequently in exams and coding problems:

- **Relative vs. long jumps:** `SJMP` uses a signed 8-bit offset (range $-128$ to $+127$ bytes, 2 bytes long), whereas `LJMP` jumps anywhere in the 64 KB code space (3 bytes long).
- **Absolute vs. long calls:** `ACALL` calls within the current 2 KB page (2 bytes long), while `LCALL` reaches the entire 64 KB space (3 bytes long).
- **Loop and compare branches:** `DJNZ` decrements a register or direct address and jumps if non-zero; `CJNE` compares two operands, jumps if unequal, and sets `CY` when the first operand is less than the second.
- **Direct bit manipulation:** `SETB`, `CLR`, `CPL`, `JB`, and `JNB` address single pins such as `P1.0` without masking the remaining seven port bits.

## Assembly programming techniques

Standard 8051 programs combine bit instructions, fixed-cycle loops, ROM tables, and pointer-based RAM loops. Original MCS-51 timing divides the oscillator clock by 12, so one machine cycle (MC) lasts $T_{\text{MC}} = 12 / f_{\text{osc}}$.

### Port toggling and time delay calculation

To generate a square wave on pin `P1.0`, toggle the bit directly and call a nested `DJNZ` delay subroutine. The comments list machine cycles per instruction.

```asm title="toggle.asm"
        ORG 0000H
MAIN:   CPL P1.0            ; 1 MC: invert P1.0
        ACALL DELAY         ; 2 MC: call delay routine
        SJMP MAIN           ; 2 MC: repeat indefinitely

DELAY:  MOV R2, #200        ; 1 MC
OUTER:  MOV R3, #250        ; 1 MC
INNER:  DJNZ R3, INNER      ; 2 MC x 250 = 500 MC
        DJNZ R2, OUTER      ; 2 MC
        RET                 ; 2 MC
        END
```

$$
\begin{aligned}
N_{\text{delay}} &= 1 + 200 \times (1 + 250 \times 2 + 2) + 2 = 100{,}603\text{ MC} \\
N_{\text{half}} &= 100{,}603 + 1 + 2 + 2 = 100{,}608\text{ MC} \\
T_{\text{half}}\text{ (at }12\text{ MHz)} &= 100{,}608 \times 1\text{ }\mu\text{s} \approx 100.61\text{ ms}
\end{aligned}
$$

At an $11.0592\text{ MHz}$ crystal ($T_{\text{MC}} \approx 1.085\text{ }\mu\text{s}$), the same half-period expands to about $109.17\text{ ms}$. Double $T_{\text{half}}$ to obtain the full square-wave period ($\approx 201.22\text{ ms}$ at $12\text{ MHz}$).

### Lookup tables

Storing fixed constants such as squares or seven-segment codes in ROM saves RAM and avoids slow runtime multiplication. `MOVC A, @A+DPTR` adds the unsigned index in `A` to `DPTR` and fetches the table entry into `A`.

```asm title="lookup.asm"
        MOV DPTR, #SQ_TBL   ; Load base address of ROM table
        MOV A, #04H         ; Index = 4 (valid range 0 to 5)
        MOVC A, @A+DPTR     ; A <- M[SQ_TBL + 4] = 16 (10H)
        MOV P2, A           ; Send result to Port 2
HERE:   SJMP HERE           ; Hold output
SQ_TBL: DB 0, 1, 4, 9, 16, 25
```

### Block copy and multi-byte arithmetic

Copying a block inside internal RAM uses `R0` and `R1` as indirect pointers alongside a loop counter in `R7`.

```asm title="block_copy.asm"
        MOV R0, #30H        ; Source start in internal RAM
        MOV R1, #50H        ; Destination start in internal RAM
        MOV R7, #08H        ; Copy 8 bytes
NEXT:   MOV A, @R0          ; Fetch source byte
        MOV @R1, A          ; Store at destination
        INC R0              ; Advance source pointer
        INC R1              ; Advance destination pointer
        DJNZ R7, NEXT       ; Repeat until R7 = 0
```

For multi-byte addition, add the least significant bytes first with `ADD`, then add higher bytes with `ADDC` so the carry flag `CY` propagates across bytes. Remember to clear `CY` with `CLR C` before starting a `SUBB` subtraction, because the 8051 has no `SUB` instruction without borrow.

:::caution[Common mistake]
Omitting `#` turns an immediate literal into a direct RAM address: `MOV A, #30H` loads the value `30H`, whereas `MOV A, 30H` reads whatever sits at RAM location `30H`. Two other frequent syntax errors are `MOV R1, R2` (register-to-register moves between `Rn` registers are invalid; route through `A`) and `PUSH A` (stack instructions require direct addresses, so write `PUSH ACC` using address `0E0H`).
:::
