---
title: "Instruction Formats and Addressing Modes"
description: "Three-, two-, one-, and zero-address CPU instruction formats and the ten addressing modes with effective address calculations."
---

A CPU instruction tells the processor which operation to run and where to find its operands. Its bit fields—an **operation code (opcode)**, an optional **mode field**, and one or more **address fields**—depend on the CPU's register layout, covered in [General Register Organization and Stack Organization](../general-register-and-stack-organization/). The **instruction format** sets how many operand addresses appear in one instruction, while the **addressing mode** defines how the processor resolves those bits into an operand.

:::note[Definition]
The **effective address (EA)** is the final memory address of the operand obtained after applying the addressing mode rule to the instruction's address field.
:::

## Instruction formats

Following Morris Mano's classification, CPUs use four instruction formats determined by the number of explicit address fields. More address fields reduce the total instruction count in a program but widen each instruction word. Fewer address fields shorten each instruction word but require extra data-movement steps.

| Format | Explicit operands | Typical storage | Trade-off |
|---|---|---|---|
| **Three-address** | Two sources, one destination | Registers or memory | Shortest program, longest instruction word |
| **Two-address** | One source, one source/destination | Registers or memory | Compact word; overwrites one source operand |
| **One-address** | One explicit plus implied `AC` | Accumulator (`AC`) | Simple encoding; needs extra load/store steps |
| **Zero-address** | None on ALU ops | Stack (`TOS`) | Shortest ALU ops; requires postfix order |

### Worked example: $X = (A + B) \times (C + D)$

Each program below evaluates $X = (A + B) \times (C + D)$, where $A, B, C, D, X$ are memory addresses, `R1` and `R2` are CPU registers, and `T` is a temporary memory location. Notice how the instruction count rises from three to eight as address fields disappear.

```asm title="three-address.asm"
ADD R1, A, B     ; R1 <- M[A] + M[B]
ADD R2, C, D     ; R2 <- M[C] + M[D]
MUL X, R1, R2    ; M[X] <- R1 * R2
```

```asm title="two-address.asm"
MOV R1, A        ; R1 <- M[A]
ADD R1, B        ; R1 <- R1 + M[B]
MOV R2, C        ; R2 <- M[C]
ADD R2, D        ; R2 <- R2 + M[D]
MUL R1, R2       ; R1 <- R1 * R2
MOV X, R1        ; M[X] <- R1
```

```asm title="one-address.asm"
LOAD A           ; AC <- M[A]
ADD B            ; AC <- AC + M[B]
STORE T          ; M[T] <- AC
LOAD C           ; AC <- M[C]
ADD D            ; AC <- AC + M[D]
MUL T            ; AC <- AC * M[T]
STORE X          ; M[X] <- AC
```

```asm title="zero-address.asm"
PUSH A           ; TOS <- A
PUSH B           ; TOS <- B
ADD              ; TOS <- A + B
PUSH C           ; TOS <- C
PUSH D           ; TOS <- D
ADD              ; TOS <- C + D
MUL              ; TOS <- (C + D) * (A + B)
POP X            ; M[X] <- TOS
```

The zero-address program follows the postfix form $AB+CD+\times$. Its arithmetic instructions hold no address field, whereas `PUSH` and `POP` still carry one memory address to move data onto and off the stack.

## Addressing modes

Processors support multiple addressing modes to give compilers flexible access to constants, pointers, arrays, and relocatable code while keeping the instruction's address field short. Processor-specific subsets appear in [8085 Instruction Set and Addressing Modes](../../unit-4/8085-instructions-and-addressing-modes/) and [8051 Instruction Set, Addressing Modes, and Programming](../../unit-5/8051-instruction-set-addressing-and-programming/).

| Mode | EA rule | Where the operand lives | Primary use |
|---|---|---|---|
| **Implied** | None | Fixed by opcode (e.g., `AC` or `TOS`) | Single-register and stack ops |
| **Immediate** | None | Inside the instruction's address field | Constants and initial values |
| **Register** | None | Inside the named CPU register $R$ | Fast temporary variables |
| **Register indirect** | $EA = R$ | Memory word pointed to by register $R$ | Pointers and table scans |
| **Auto-increment** | $EA = R$, then $R \leftarrow R + 1$ | Memory word at $R$ before increment | Stepping forward through arrays |
| **Auto-decrement** | $R \leftarrow R - 1$, then $EA = R$ | Memory word at $R$ after decrement | Stack push and reverse scans |
| **Direct** | $EA = AD$ | Memory word at address field $AD$ | Fixed global variables |
| **Indirect** | $EA = M[AD]$ | Memory word addressed by pointer $M[AD]$ | Dynamic memory references |
| **Relative** | $EA = PC + AD$ | Memory word relative to updated `PC` | Branches and position-independent code |
| **Indexed** | $EA = XR + AD$ | Offset `XR` added to base address $AD$ | Array indexing |
| **Base register** | $EA = BR + AD$ | Base `BR` added to displacement $AD$ | Program relocation |

```mermaid
flowchart LR
    A["Address field AD"] --> D["Direct: EA = AD"]
    A --> I["Indirect: EA = M[AD]"]
    A --> R["Relative: EA = PC + AD"]
    A --> X["Indexed: EA = XR + AD"]
    A --> B["Base reg: EA = BR + AD"]
    D --> M["Read operand M[EA]"]
    I --> M
    R --> M
    X --> M
    B --> M
```

### Worked example: effective address and operand

A two-word `LOAD to AC` instruction occupies addresses `200` (opcode and mode) and `201` (address field `AD = 500`). After fetching both words, `PC = 202`. The CPU registers hold `R1 = 400`, `XR = 100`, and `BR = 300`, and relevant memory locations contain the values below.

| Memory address | `201` | `399` | `400` | `500` | `600` | `702` | `800` |
|---|---|---|---|---|---|---|---|
| **Contents** | `500` | `450` | `700` | `800` | `900` | `325` | `300` |

| Mode | Calculation | EA | Value loaded into `AC` |
|---|---|---|---|
| **Direct** | $EA = AD = 500$ | `500` | `M[500] = 800` |
| **Immediate** | Operand is $AD$ (no fetch) | — | `500` |
| **Indirect** | $EA = M[500] = 800$ | `800` | `M[800] = 300` |
| **Relative** | $EA = PC + 500 = 202 + 500$ | `702` | `M[702] = 325` |
| **Indexed** | $EA = XR + 500 = 100 + 500$ | `600` | `M[600] = 900` |
| **Base register** | $EA = BR + 500 = 300 + 500$ | `800` | `M[800] = 300` |
| **Register** | Operand is `R1` (no memory) | — | `400` |
| **Register indirect** | $EA = R1 = 400$ | `400` | `M[400] = 700` |
| **Auto-increment** | Use `400`, then `R1` $\leftarrow$ `401` | `400` | `M[400] = 700` |
| **Auto-decrement** | `R1` $\leftarrow$ `399`, then use `399` | `399` | `M[399] = 450` |

Note that **implied** mode does not apply to `LOAD` because it requires a source operand; an instruction such as `CMA` uses implied mode to complement `AC` directly.

:::caution[Common mistake]
In relative addressing, always add the displacement to the **incremented `PC`** pointing to the next instruction (`202`), never the instruction's starting address (`200`). Using `200` shifts the effective address by the instruction length and produces the wrong operand. Also keep **auto-increment** post-incremented (read then add) and **auto-decrement** pre-decremented (subtract then read).
:::
