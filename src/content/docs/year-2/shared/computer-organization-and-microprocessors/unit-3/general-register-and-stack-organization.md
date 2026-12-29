---
title: "General Register Organization and Stack Organization"
description: "Seven-register CPU bus organization, 14-bit control word encoding, register and memory stacks, and Reverse Polish Notation evaluation."
---

Accessing main memory for every intermediate value slows a CPU down. Storing pointers, counters, return addresses, and temporary results inside CPU registers avoids repeated memory cycles. A **stack** further speeds up expression evaluation and subroutine handling, pairing directly with the zero-address instructions covered in [instruction formats and addressing modes](../instruction-formats-and-addressing-modes/).

## General register organization

In Morris Mano's general register organization, seven CPU registers (`R1` through `R7`) share a common bus network wired to an Arithmetic Logic Unit (ALU). Two 8-to-1 multiplexers feed the ALU inputs, and a 3-to-8 decoder selects which register captures the ALU output on the next clock edge.

```mermaid
flowchart LR
    IN["External Input"] --> MUXA["MUX A (8-to-1)"]
    IN --> MUXB["MUX B (8-to-1)"]
    REG["Registers R1–R7"] --> MUXA
    REG --> MUXB
    MUXA -->|"Bus A (SELA)"| ALU["ALU (OPR)"]
    MUXB -->|"Bus B (SELB)"| ALU
    ALU --> OUT["External Output"]
    ALU -->|"Output Bus"| REG
    DEC["3-to-8 Decoder (SELD)"] -->|"Load"| REG
```

Each block executes one register-to-register micro-operation per clock cycle.

- **Two 8-to-1 multiplexers (`MUX A`, `MUX B`):** Route either external input data (code `000`) or one of `R1`–`R7` onto Bus A and Bus B as ALU operands.
- **Arithmetic Logic Unit (ALU):** Combines Bus A and Bus B according to the 5-bit `OPR` code and places the result on the Output bus.
- **3-to-8 decoder (`SELD`):** Drives the load input of the destination register; code `000` disables all loads so the result leaves only via external output.

## Control word encoding

Four selection fields pack into a **14-bit control word** that specifies one complete micro-operation: `SELA` (3 bits), `SELB` (3 bits), `SELD` (3 bits), and `OPR` (5 bits). The table below maps the 3-bit select codes and the standard 5-bit ALU operation codes.

| Binary code | `SELA` / `SELB` | `SELD` |
|---|---|---|
| `000` | Input | None |
| `001`–`111` | `R1`–`R7` | `R1`–`R7` |

| `OPR` code | Operation | Symbol |
|---|---|---|
| `00000` | Transfer `A` | `TSFA` |
| `00001` | Increment `A` | `INCA` |
| `00010` | Add `A + B` | `ADD` |
| `00101` | Subtract `A - B` | `SUB` |
| `00110` | Decrement `A` | `DECA` |
| `01000` | AND `A` and `B` | `AND` |
| `01010` | OR `A` and `B` | `OR` |
| `01100` | XOR `A` and `B` | `XOR` |
| `01110` | Complement `A` | `COMA` |
| `10000` | Shift right `A` | `SHRA` |
| `11000` | Shift left `A` | `SHLA` |

### Worked example: encoding $R1 \leftarrow R2 - R3$

Encode the micro-operation $R1 \leftarrow R2 - R3$ into a 14-bit control word.

**Step 1.** Place `R2` on Bus A (`SELA = 010`) and `R3` on Bus B (`SELB = 011`).

**Step 2.** Select destination `R1` (`SELD = 001`) and ALU subtraction (`OPR = 00101`).

**Answer:** `010 011 001 00101`.

## Stack organization

A stack stores data in strict Last-In, First-Out (LIFO) order and uses a **stack pointer (`SP`)** to hold the address of the top item. CPUs implement either a small hardware **register stack** or a larger **memory stack** carved out of main memory.

:::note[Definition]
A **stack** is a LIFO storage structure in which both insertion (`PUSH`) and deletion (`POP`) happen at one end called the top, addressed by `SP`.
:::

For a 64-word register stack (addresses `0` to `63`, 6-bit `SP`), two 1-bit flags prevent errors: `EMTY` is `1` when empty, and `FULL` is `1` when full. Initially $SP \leftarrow 0$, $EMTY \leftarrow 1$, and $FULL \leftarrow 0$.

When $FULL = 0$, a `PUSH` increments `SP` first and writes `DR` into the new slot; the 64th item wraps `SP` from `63` to `0` and sets `FULL`. When $EMTY = 0$, a `POP` reads `M[SP]` into `DR` first and then decrements `SP`.

$$
\text{PUSH:}\quad SP \leftarrow SP + 1,\quad M[SP] \leftarrow DR,\quad \text{if } (SP = 0)\text{ then } FULL \leftarrow 1,\quad EMTY \leftarrow 0
$$

$$
\text{POP:}\quad DR \leftarrow M[SP],\quad SP \leftarrow SP - 1,\quad \text{if } (SP = 0)\text{ then } EMTY \leftarrow 1,\quad FULL \leftarrow 0
$$

A memory stack grows downward toward lower addresses, starting from an initial high address (such as `4001`) so the stack can share main memory with program and data segments.

| Feature | Register stack | Memory stack |
|---|---|---|
| Storage | Dedicated 64-word register array | Region of main memory |
| `PUSH` sequence | $SP \leftarrow SP + 1$; $M[SP] \leftarrow DR$ | $SP \leftarrow SP - 1$; $M[SP] \leftarrow DR$ |
| `POP` sequence | $DR \leftarrow M[SP]$; $SP \leftarrow SP - 1$ | $DR \leftarrow M[SP]$; $SP \leftarrow SP + 1$ |
| Limit checking | Hardware `FULL` and `EMTY` flags | Software or memory-limit compare |

## Reverse Polish Notation and evaluation

Arithmetic expressions appear in three notations: **infix** ($A + B$), **prefix** ($+AB$), and **postfix** or **Reverse Polish Notation** ($AB+$). Postfix places each operator immediately after its operands, removes all parentheses, and evaluates in a single left-to-right pass on a stack.

### Worked example: converting and evaluating $(3 + 4) \times 5 - 6 / 2$

Convert $(3 + 4) \times 5 - 6 / 2$ to postfix and evaluate it with a stack.

**Step 1.** Convert inner sub-expressions first: $(3 + 4)$ becomes `3 4 +`, multiplying by `5` gives `3 4 + 5 *`, and `6 / 2` becomes `6 2 /`.

**Step 2.** Apply the final subtraction to obtain the postfix string `3 4 + 5 * 6 2 / -`.

**Step 3.** Scan left to right: push every operand, and for each operator pop the right operand, pop the left operand, compute, and push the result.

| Token | Action | Stack (bottom to top) |
|---|---|---|
| `3`, `4` | Push `3`, push `4` | `[3, 4]` |
| `+` | Pop `4` and `3`, push `3 + 4 = 7` | `[7]` |
| `5` | Push `5` | `[7, 5]` |
| `*` | Pop `5` and `7`, push `7 * 5 = 35` | `[35]` |
| `6`, `2` | Push `6`, push `2` | `[35, 6, 2]` |
| `/` | Pop `2` and `6`, push `6 / 2 = 3` | `[35, 3]` |
| `-` | Pop `3` and `35`, push `35 - 3 = 32` | `[32]` |

**Answer:** `3 4 + 5 * 6 2 / -`, which evaluates to `32`.

:::caution[Common mistake]
In postfix evaluation, the first value popped is the **right** operand and the second value popped is the **left** operand. Computing `3 - 35` instead of `35 - 3` or `2 / 6` instead of `6 / 2` gives the wrong sign or reciprocal.
:::
