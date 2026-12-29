---
title: "Microprogram Example and Control Unit Design"
description: "Mano's 20-bit microinstruction format, symbolic and binary microprogram routines, microprogram sequencer design, and hardwired versus microprogrammed control."
---

Building on [control memory and address sequencing](../control-memory-and-address-sequencing/), Morris Mano's microprogrammed computer illustrates how real machine instructions are encoded in control memory and executed by dedicated sequencing hardware. It separates data-path execution from next-address selection so every instruction reduces to a compact stored routine.

:::note[Definition]
A **microprogram** is a sequence of binary microinstructions in control memory whose decoded fields generate register transfers and select the next control memory address.
:::

## Mano Microprogrammed Computer and Format

The computer has a `2048 × 16` main memory, 11-bit `AR` and `PC`, and 16-bit `DR` and `AC`, paired with a `128 × 20` control memory and 7-bit `CAR` and `SBR`. Each 16-bit machine instruction contains a 1-bit indirect flag `I` (bit 15), a 4-bit opcode (bits 14–11), and an 11-bit address (bits 10–0).

Each 20-bit microinstruction splits into six fields: `F1`, `F2`, `F3` (3 bits each) for microoperations, `CD` (2 bits) for the branch condition, `BR` (2 bits) for the branch type, and `AD` (7 bits) for the target control memory address. Dividing microoperations into three mutually exclusive fields lets up to three transfers run in the same clock cycle without conflicting on the same register.

| Code | F1 Microoperation | F2 Microoperation | F3 Microoperation |
|---|---|---|---|
| `000` | None (`NOP`) | None (`NOP`) | None (`NOP`) |
| `001` | `ADD`: $AC \leftarrow AC + DR$ | `SUB`: $AC \leftarrow AC - DR$ | `XOR`: $AC \leftarrow AC \oplus DR$ |
| `010` | `CLRAC`: $AC \leftarrow 0$ | `OR`: $AC \leftarrow AC \lor DR$ | `COM`: $AC \leftarrow \overline{AC}$ |
| `011` | `INCAC`: $AC \leftarrow AC + 1$ | `AND`: $AC \leftarrow AC \land DR$ | `SHL`: $AC \leftarrow \text{shl } AC$ |
| `100` | `DRTAC`: $AC \leftarrow DR$ | `READ`: $DR \leftarrow M[AR]$ | `SHR`: $AC \leftarrow \text{shr } AC$ |
| `101` | `DRTAR`: $AR \leftarrow DR(0\text{--}10)$ | `ACTDR`: $DR \leftarrow AC$ | `INCPC`: $PC \leftarrow PC + 1$ |
| `110` | `PCTAR`: $AR \leftarrow PC$ | `INCDR`: $DR \leftarrow DR + 1$ | `ARTPC`: $PC \leftarrow AR$ |
| `111` | `WRITE`: $M[AR] \leftarrow DR$ | `PCTDR`: $DR(0\text{--}10) \leftarrow PC$ | Reserved |

The `CD` and `BR` fields govern branching by pairing a selected status bit with a next-address rule.

| Code | CD | Tested Bit | BR | Next-Address Action |
|---|---|---|---|---|
| `00` | `U` | Always `1` | `JMP` | If cond = 1, $CAR \leftarrow AD$; else $CAR \leftarrow CAR + 1$ |
| `01` | `I` | $DR(15)$ | `CALL` | If cond = 1, $CAR \leftarrow AD$ and $SBR \leftarrow CAR + 1$; else $CAR \leftarrow CAR + 1$ |
| `10` | `S` | $AC(15)$ | `RET` | $CAR \leftarrow SBR$ (unconditional) |
| `11` | `Z` | $AC = 0$ | `MAP` | $CAR(2\text{--}5) \leftarrow DR(11\text{--}14)$, $CAR(0,1,6) \leftarrow 0$ |

## Symbolic and Binary Microprogram

Mapping inserts the 4-bit opcode into bits 2–5 of `CAR` with zeros elsewhere, giving each instruction a 4-word block starting at a multiple of four: `ADD` (`0000`) at `0`, `BRANCH` (`0001`) at `4`, `STORE` (`0010`) at `8`, and `EXCHANGE` (`0011`) at `12`. The shared `FETCH` routine occupies addresses `64`–`66`, and the indirect subroutine `INDRCT` occupies `67`–`68`.

| Addr | Label | Microops | CD | BR | AD | Binary (`F1 F2 F3 CD BR AD`) |
|---|---|---|---|---|---|---|
| `0` | `ADD` | `NOP` | `I` | `CALL` | `INDRCT` | `000 000 000 01 01 1000011` |
| `1` | — | `READ` | `U` | `JMP` | `NEXT` | `000 100 000 00 00 0000010` |
| `2` | — | `ADD` | `U` | `JMP` | `FETCH` | `001 000 000 00 00 1000000` |
| `4` | `BRANCH` | `NOP` | `S` | `JMP` | `OVER` | `000 000 000 10 00 0000110` |
| `5` | — | `NOP` | `U` | `JMP` | `FETCH` | `000 000 000 00 00 1000000` |
| `6` | `OVER` | `NOP` | `I` | `CALL` | `INDRCT` | `000 000 000 01 01 1000011` |
| `7` | — | `ARTPC` | `U` | `JMP` | `FETCH` | `000 000 110 00 00 1000000` |
| `8` | `STORE` | `NOP` | `I` | `CALL` | `INDRCT` | `000 000 000 01 01 1000011` |
| `9` | — | `ACTDR` | `U` | `JMP` | `NEXT` | `000 101 000 00 00 0001010` |
| `10` | — | `WRITE` | `U` | `JMP` | `FETCH` | `111 000 000 00 00 1000000` |
| `12` | `EXCHANGE` | `NOP` | `I` | `CALL` | `INDRCT` | `000 000 000 01 01 1000011` |
| `13` | — | `READ` | `U` | `JMP` | `NEXT` | `000 100 000 00 00 0001110` |
| `14` | — | `ACTDR, DRTAC` | `U` | `JMP` | `NEXT` | `100 101 000 00 00 0001111` |
| `15` | — | `WRITE` | `U` | `JMP` | `FETCH` | `111 000 000 00 00 1000000` |
| `64` | `FETCH` | `PCTAR` | `U` | `JMP` | `NEXT` | `110 000 000 00 00 1000001` |
| `65` | — | `READ, INCPC` | `U` | `JMP` | `NEXT` | `000 100 101 00 00 1000010` |
| `66` | — | `DRTAR` | `U` | `MAP` | `0` | `101 000 000 00 11 0000000` |
| `67` | `INDRCT` | `READ` | `U` | `JMP` | `NEXT` | `000 100 000 00 00 1000100` |
| `68` | — | `DRTAR` | `U` | `RET` | `0` | `101 000 000 00 10 0000000` |

Tracing an indirect `EXCHANGE` instruction (`I = 1`, opcode `0011`, address field `500`) clarifies the sequence. At `64`, `AR` receives `PC`; at `65`, the instruction enters `DR` and `PC` increments; at `66`, `AR` receives `500` while `MAP` loads `0001100` (`12`) into `CAR`. Because `I = 1`, location `12` saves `13` in `SBR` and jumps to `INDRCT` (`67`), where `M[500]` is read and placed in `AR` (`68`) before `RET` restores `13`. Address `13` reads the target operand into `DR`, address `14` swaps `AC` and `DR` simultaneously (`DRTAC` in `F1`, `ACTDR` in `F2`) using edge-triggered flip-flops, and address `15` writes the old `AC` back to memory before jumping to `64`.

## Control Unit and Microprogram Sequencer

Decoding the microinstruction fields requires three `3 × 8` decoders for `F1`, `F2`, and `F3`, leaving each decoder's output `0` unused for `NOP`. Decoder outputs drive the ALU and combine through OR gates into register controls: for example, `DRTAC` plus all arithmetic and logic outputs drive the load input of `AC`, while `DRTAR` and `PCTAR` OR into the load input of `AR`.

The **microprogram sequencer** computes the next 7-bit control memory address using `CAR`, `SBR`, an incrementer, a 7-bit `4 × 1` multiplexer (`MUX1`), a status-bit multiplexer (`MUX2`), and combinational input logic.

```mermaid
flowchart LR
  CM["Control Memory (128x20)"] -->|"CD"| M2["MUX2 (U, I, S, Z)"]
  CM -->|"BR (I1, I0)"| IL["Input Logic"]
  M2 -->|"T"| IL
  IL -->|"S1, S0"| M1["MUX1 (4x1, 7-bit)"]
  IL -->|"L"| SBR["SBR (7-bit)"]
  CM -->|"AD (0-6)"| M1
  MAP["MAP (0, op, 00)"] --> M1
  SBR --> M1
  INC["Incrementer"] --> M1
  INC --> SBR
  M1 --> CAR["CAR (7-bit)"]
  CAR --> CM
  CAR --> INC
```

`MUX2` selects the single condition bit `T` from `{1, I, S, Z}`. Input logic receives `BR` bits `I1`, `I0` and `T`, then asserts `S1`, `S0` (selecting `CAR + 1`, `AD`, `SBR`, or `MAP`) and `L` (loading `CAR + 1` into `SBR`).

| $I_1$ | $I_0$ | $T$ | $S_1$ | $S_0$ | $L$ | Sequencer Operation |
|---|---|---|---|---|---|---|
| `0` | `0` | `0` | `0` | `0` | `0` | $CAR \leftarrow CAR + 1$ |
| `0` | `0` | `1` | `0` | `1` | `0` | $CAR \leftarrow AD$ (branch) |
| `0` | `1` | `0` | `0` | `0` | `0` | $CAR \leftarrow CAR + 1$ |
| `0` | `1` | `1` | `0` | `1` | `1` | $CAR \leftarrow AD$, $SBR \leftarrow CAR + 1$ (call) |
| `1` | `0` | `0` or `1` | `1` | `0` | `0` | $CAR \leftarrow SBR$ (return) |
| `1` | `1` | `0` or `1` | `1` | `1` | `0` | $CAR \leftarrow \text{MAP}$ (opcode map) |

Minimizing each output column yields the three gate equations implemented by the input logic circuit:

$$
S_1 = I_1
$$

$$
S_0 = I_1 I_0 + \overline{I_1} T
$$

$$
L = \overline{I_1} I_0 T
$$

## Hardwired vs. Microprogrammed Control

Choosing between [hardwired control](../timing-control-and-instruction-cycle/) and microprogrammed control trades raw execution speed against design regularity and ease of modification.

| Feature | Hardwired Control | Microprogrammed Control |
|---|---|---|
| Signal generation | Combinational logic gates and flip-flops | Microinstructions fetched from control memory |
| Execution speed | Faster (no control-memory read latency) | Slower (limited by control-memory access time) |
| Modification | Requires physical rewiring or redesign | Update microprogram in ROM or WCS |
| Design complexity | Grows rapidly with large instruction sets | Systematic and modular, like software |
| Best suited for | RISC processors and high-speed paths | CISC processors with complex instructions |
| Control cost | Higher engineering cost for complex ISAs | Additional control-memory hardware cost |

:::caution[Common mistake]
In the `MAP` address formula, students often place the 4-bit opcode at bits 3–6 (`op, 000`) instead of bits 2–5 (`0, op, 00`). With `0, op, 00`, `ADD` maps to `0`, `BRANCH` to `4`, `STORE` to `8`, and `EXCHANGE` to `12`, keeping the `FETCH` routine cleanly isolated at address `64` (`1000000`).
:::
