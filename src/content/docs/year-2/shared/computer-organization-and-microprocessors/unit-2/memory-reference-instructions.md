---
title: "Memory-Reference Instructions"
description: "Execution RTL micro-operations (T4–T6), control flowchart, and worked traces for BSA and ISZ in the Basic Computer."
---

Once the Basic Computer fetches an instruction, decodes its opcode, and resolves indirect addressing, the control unit enters execution at timing signal `T4`. Register-reference instructions finish at `T3`, as covered in [Timing and Control Unit and the Instruction Cycle](../timing-control-and-instruction-cycle/), while I/O instructions are handled in [Input-Output Configuration and Interrupt Cycle](../input-output-and-interrupt/). The seven memory-reference instructions decoded by `D0` through `D6` (with formats detailed in [Instruction Codes, Computer Registers, and Instructions](../instruction-codes-registers-and-instructions/)) execute during `T4` through `T6`.

:::note[Definition]
A **memory-reference instruction** operates on an operand or target address in main memory. When execution begins at `T4`, `AR` already holds the 12-bit effective address and `PC` already points to the next instruction.
:::

## Complete RTL micro-operations (T4–T6)

In Mano's Basic Computer, the memory data output connects to the common bus, but the accumulator (`AC`) receives arithmetic and logic inputs from the data register (`DR`), not directly from memory. Instructions that combine or load a memory word into `AC`, or modify a word in place, therefore read the operand into `DR` at `T4` before completing execution at `T5` or `T6`.

| Mnemonic | Decoder | Opcode (D/I) | Execution RTL (all values hexadecimal where noted) | Ends |
|---|---|---|---|---|
| `AND` | `D0` | `0` / `8` | $D_0 T_4: DR \leftarrow M[AR]$ <br/> $D_0 T_5: AC \leftarrow AC \land DR, \; SC \leftarrow 0$ | `T5` |
| `ADD` | `D1` | `1` / `9` | $D_1 T_4: DR \leftarrow M[AR]$ <br/> $D_1 T_5: AC \leftarrow AC + DR, \; E \leftarrow C_{out}, \; SC \leftarrow 0$ | `T5` |
| `LDA` | `D2` | `2` / `A` | $D_2 T_4: DR \leftarrow M[AR]$ <br/> $D_2 T_5: AC \leftarrow DR, \; SC \leftarrow 0$ | `T5` |
| `STA` | `D3` | `3` / `B` | $D_3 T_4: M[AR] \leftarrow AC, \; SC \leftarrow 0$ | `T4` |
| `BUN` | `D4` | `4` / `C` | $D_4 T_4: PC \leftarrow AR, \; SC \leftarrow 0$ | `T4` |
| `BSA` | `D5` | `5` / `D` | $D_5 T_4: M[AR] \leftarrow PC, \; AR \leftarrow AR + 1$ <br/> $D_5 T_5: PC \leftarrow AR, \; SC \leftarrow 0$ | `T5` |
| `ISZ` | `D6` | `6` / `E` | $D_6 T_4: DR \leftarrow M[AR]$ <br/> $D_6 T_5: DR \leftarrow DR + 1$ <br/> $D_6 T_6: M[AR] \leftarrow DR, \; \text{if } (DR = 0) \text{ then } (PC \leftarrow PC + 1), \; SC \leftarrow 0$ | `T6` |

Three hardware constraints explain why these sequences differ in length:

- **Read through `DR`:** `AND`, `ADD`, `LDA`, and `ISZ` all begin with $T_4: DR \leftarrow M[AR]$, so their memory-read control logic merges into one shared gate term. For `ADD`, the carry-out updates flip-flop `E` on the same clock edge as `AC`.
- **Single-cycle writes and branches:** `STA` writes `AC` straight onto the common bus into `M[AR]`, and `BUN` copies `AR` straight into `PC`, so both finish at `T4`.
- **Resetting `SC`:** Every final micro-operation clears the sequence counter (`SC` $\leftarrow 0$), returning control to `T0` for the next fetch cycle.

## Control flowchart

The control flowchart below summarizes execution from the start of `T4` for all seven instructions. Sharing the `T4` read path across `D0`, `D1`, `D2`, and `D6` simplifies the hardwired control unit while keeping each instruction's critical path as short as the bus architecture allows.

```mermaid
flowchart TD
    START(["Decode D0–D6 at T4"])
    START -->|"D0, D1, D2, D6"| RD["T4: DR ← M[AR]"]
    RD -->|"D0 AND"| AND5["T5: AC ← AC ∧ DR, SC ← 0"]
    RD -->|"D1 ADD"| ADD5["T5: AC ← AC + DR, E ← Cout, SC ← 0"]
    RD -->|"D2 LDA"| LDA5["T5: AC ← DR, SC ← 0"]
    RD -->|"D6 ISZ"| ISZ5["T5: DR ← DR + 1"]
    ISZ5 --> ISZ6["T6: M[AR] ← DR; if DR = 0, PC ← PC + 1; SC ← 0"]
    START -->|"D3 STA"| STA4["T4: M[AR] ← AC, SC ← 0"]
    START -->|"D4 BUN"| BUN4["T4: PC ← AR, SC ← 0"]
    START -->|"D5 BSA"| BSA4["T4: M[AR] ← PC, AR ← AR + 1"]
    BSA4 --> BSA5["T5: PC ← AR, SC ← 0"]
```

## Branch and Save Return Address (BSA)

The Basic Computer has no hardware stack, so `BSA` implements subroutine calls by storing the return address directly at the effective address `AR` and starting the subroutine at `AR + 1`. Because `M[AR]` needs the original `AR` while `PC` needs `AR + 1`, the operation takes two cycles: `T4` writes `PC` to `M[AR]` and increments `AR`, and `T5` loads the updated `AR` into `PC`.

### Worked example: BSA subroutine call trace

Assume the instruction `5135` (`BSA 135`, direct, hexadecimal addresses) sits at location `020`. The subroutine body begins at `136` and ends with `C135` (`BUN I 135`, indirect branch through `135`).

| Step | Event / RTL | `AR` | `PC` | `M[135]` |
|---|---|---|---|---|
| End of `T3` | Fetch incremented `PC`; decode loaded `AR` | `135` | `021` | (old value) |
| `D5 T4` | `M[AR]` $\leftarrow$ `PC`, `AR` $\leftarrow$ `AR + 1` | `136` | `021` | `021` |
| `D5 T5` | `PC` $\leftarrow$ `AR`, `SC` $\leftarrow 0$ | `136` | `136` | `021` |
| Subroutine end | `BUN I 135`: `T3` reads `M[135]`, `T4` loads `PC` | `021` | `021` | `021` |

Because `M[135]` holds only one return address, a second `BSA 135` before returning would overwrite `021`. Therefore, `BSA` does **not** support recursive calls directly.

## Increment and Skip if Zero (ISZ)

`ISZ` provides counted loop control in three timing signals. Since main memory cannot increment a word internally, `T4` reads `M[AR]` into `DR`, `T5` increments `DR`, and `T6` writes `DR` back while incrementing `PC` if `DR = 0` to skip the instruction immediately following `ISZ`.

### Worked example: repeating a loop three times

Place the loop body at `010`–`012`, `ISZ 050` at `013`, `BUN 010` at `014`, and the exit instruction at `015`. To execute the body 3 times, initialize counter `M[050]` to $-3$ in 16-bit 2's complement (`FFFD`).

| Iteration | `DR` after `T4` | `DR` after `T5` | `M[050]` after `T6` | `DR = 0`? | Next `PC` |
|---|---|---|---|---|---|
| 1 | `FFFD` (−3) | `FFFE` (−2) | `FFFE` | No | `014` (`BUN 010`) |
| 2 | `FFFE` (−2) | `FFFF` (−1) | `FFFF` | No | `014` (`BUN 010`) |
| 3 | `FFFF` (−1) | `0000` (0) | `0000` | Yes | `015` (exit loop) |

:::caution[Common mistake]
Do not combine `BSA` into one cycle as $T_4: M[AR] \leftarrow PC, \; PC \leftarrow AR + 1$; the Basic Computer increments `AR` during `T4` and loads `PC` from `AR` at `T5`. For `ISZ`, always initialize the loop counter to $-N$ in 2's complement—loading `+3` increments through `FFFF` to `0000` and runs 65,533 iterations instead of 3.
:::
