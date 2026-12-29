---
title: "Interfacing ADC, DAC, and Stepper Motor"
description: "How to interface ADC0804/ADC0808 converters, the DAC0808 waveform generator, and unipolar or bipolar stepper motors with the Intel 8051 microcontroller."
---

The [8051 microcontroller](../8051-microcontroller-architecture/) handles only digital logic and delivers a few milliamperes per pin. Embedded systems therefore use ADCs to read analog voltages, DACs to output waveforms, and drivers to power motor coils. Displays, keypads, and sensors appear in [Interfacing LCD, Keyboard, and Sensors](../microcontroller-interfacing-lcd-keyboard-sensors/).

## ADC0804 and ADC0808 interfacing

The ADC0804 (single-channel) and ADC0808 (8-channel) are 8-bit successive-approximation converters that map an analog voltage to a digital code from `00H` to `0FFH` (256 discrete levels). On an 8051, the converter's data bus connects to `P1`, while handshake control pins connect to `P2`.

The smallest analog change that increments the output code by one bit is the **step size** (resolution):

$$
\text{Step size} = \frac{V_{\text{ref}}}{2^n} = \frac{2 \times (V_{\text{ref}}/2)}{256}
$$

When $V_{\text{ref}}/2$ is left open on the ADC0804, it defaults to $2.5\text{ V}$, giving $V_{\text{ref}} = 5\text{ V}$ and a step size of $19.53\text{ mV}$. Setting $V_{\text{ref}}/2 = 1.28\text{ V}$ yields $V_{\text{ref}} = 2.56\text{ V}$ and a clean $10\text{ mV}$ step, so an input of $1.50\text{ V}$ produces $1.50 / 0.01 = 150$, or `96H`.

| Feature | ADC0804 | ADC0808 |
|---|---|---|
| Channels | 1 differential pair | 8 (`IN0`–`IN7`) |
| Select pins | None | `A`, `B`, `C`, and `ALE` |
| Reference | $V_{\text{ref}}/2$ (default $2.5\text{ V}$) | $V_{\text{ref}}(+)$ and $V_{\text{ref}}(-)$ |
| Handshake | $\overline{\text{WR}}$ starts; $\overline{\text{INTR}}$ low | `SC` starts; `EOC` signals |
| Output | $\overline{\text{CS}} = 0$, $\overline{\text{RD}} = 0$ | `OE` high |

With $\overline{\text{CS}}$ grounded, $\overline{\text{RD}}$ on `P2.5`, $\overline{\text{WR}}$ on `P2.6`, and $\overline{\text{INTR}}$ on `P2.7`, the 8051 follows this handshake to read `P1`.

```mermaid
flowchart LR
  S["Pull WR low then high"] --> W(["INTR low?"])
  W -- "No" --> W
  W -- "Yes" --> R["Pull RD low"]
  R --> D["Read P1 into A"]
  D --> E["Pull RD high"]
```

A polling loop written with the [8051 instruction set](../8051-instruction-set-addressing-and-programming/) implements this handshake directly:

```asm title="adc0804_read.asm"
        MOV P1, #0FFH     ; P1 as input
HERE:   CLR P2.6          ; WR low
        SETB P2.6         ; Start conversion
WAIT:   JB P2.7, WAIT     ; Wait for INTR low
        CLR P2.5          ; RD low
        MOV A, P1         ; Read byte
        SETB P2.5         ; RD high
        SJMP HERE
```

:::caution[Common mistake]
Substituting $V_{\text{ref}}/2$ directly as the numerator of the step-size formula gives half the true step size. Always double $V_{\text{ref}}/2$ first to obtain full-scale $V_{\text{ref}}$.
:::

## DAC0808 interfacing and waveform generation

The DAC0808 converts an 8-bit byte $D$ (bits $D_7$ MSB to $D_0$ LSB) written to Port `P1` into a proportional sink current $I_{\text{out}}$. An external operational amplifier wired as a current-to-voltage converter with feedback resistor $R_f$ turns this current into a positive voltage $V_{\text{out}}$:

$$
I_{\text{out}} = I_{\text{ref}}\left(\frac{D_7}{2} + \frac{D_6}{4} + \cdots + \frac{D_0}{256}\right) = I_{\text{ref}} \cdot \frac{D}{256}
$$

$$
V_{\text{out}} = I_{\text{out}} \times R_f, \qquad \text{where } I_{\text{ref}} = \frac{V_{\text{ref}}}{R_{\text{ref}}}
$$

For $V_{\text{ref}} = +10\text{ V}$, $R_{\text{ref}} = 5\text{ k}\Omega$, and $R_f = 5\text{ k}\Omega$, we get $I_{\text{ref}} = 2\text{ mA}$. Writing `80H` ($D = 128$) gives $I_{\text{out}} = 1\text{ mA}$ and $V_{\text{out}} = 5.0\text{ V}$, while `0FFH` ($D = 255$) produces $9.96\text{ V}$.

![8051, DAC0808, and op-amp I-to-V circuit](./images/microcontroller-interfacing-adc-dac-stepper-motor-dac0808-8051.jpg)

Looping values to `P1` generates three common waveforms:

- **Square wave:** Alternate `00H` and `0FFH` with equal delays; adjust delays to change frequency or duty cycle.
- **Ramp (sawtooth) wave:** Increment `A` from `00H` to `0FFH`, output to `P1`, and wrap to `00H`.
- **Triangular wave:** Increment `A` from `00H` to `0FFH`, then decrement back to `00H` repeatedly.

## Stepper motor interfacing with ULN2003

A stepper motor turns digital pulses into fixed rotational steps for open-loop positioning. Because motor coils draw hundreds of milliamperes and cause inductive flyback spikes, the 8051 uses a **ULN2003** Darlington array rated at $500\text{ mA}$ per channel, with `COM` tied to the supply rail for its internal freewheeling diodes.

| Attribute | Unipolar motor | Bipolar motor |
|---|---|---|
| Stator windings | Center-tapped (5 or 6 wires) | No center tap (4 wires) |
| Coil current | Single direction per half-coil | Reversed using an H-bridge |
| Typical driver IC | ULN2003 Darlington array | L293D dual H-bridge |
| Torque per frame | Moderate | Higher (entire coil energized) |

The rotation produced by a single full step is the **step angle**:

$$
\text{Step angle} = \frac{360^\circ}{N_{\text{steps/rev}}}
$$

A motor rated at $1.8^\circ$ per step requires $360^\circ / 1.8^\circ = 200$ full steps per revolution. Driving it in **half-step mode** alternates single-coil and two-coil excitation, halving the angle to $0.9^\circ$ and doubling resolution to $400$ steps per revolution.

With coils D, C, B, and A wired through the ULN2003 to `P1.3`–`P1.0`, the table below lists the 4-bit excitation sequences for clockwise (CW) rotation.

| Step | Full-step (`DCBA`) | Full-step hex | Half-step (`DCBA`) | Half-step hex |
|---|---|---|---|---|
| 1 | `0011` | `03H` | `0001` | `01H` |
| 2 | `0110` | `06H` | `0011` | `03H` |
| 3 | `1100` | `0CH` | `0010` | `02H` |
| 4 | `1001` | `09H` | `0110` | `06H` |
| 5 | — | — | `0100` | `04H` |
| 6 | — | — | `1100` | `0CH` |
| 7 | — | — | `1000` | `08H` |
| 8 | — | — | `1001` | `09H` |

Reversing the sequence (`09H`, `0CH`, `06H`, `03H` or steps 8 to 1) produces counterclockwise (CCW) motion. Duplicating the nibble in a byte (`66H`, `0CCH`, `99H`, `33H`) lets `RL A` or `RR A` step continuously.

:::note[Definition]
**Full-step (two-phase)** mode energizes two adjacent coils per step for higher torque; **half-step** mode alternates one and two coils to double angular resolution.
:::
