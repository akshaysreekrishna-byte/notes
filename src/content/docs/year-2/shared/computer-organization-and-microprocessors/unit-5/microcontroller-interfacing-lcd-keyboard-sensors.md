---
title: "Interfacing LCD, Keyboard, and Sensors"
description: "How to interface a 16x2 HD44780 LCD, a 4x4 matrix keypad, and analog or digital sensors such as the LM35 with the 8051 microcontroller."
---

Using the I/O ports from [8051 Microcontroller Architecture](../8051-microcontroller-architecture/), the 8051 drives a character LCD, scans a matrix keypad, and reads conditioned sensor signals to monitor its physical environment.

## 16x2 character LCD interfacing

A standard 16x2 HD44780 LCD displays 2 rows of 16 ASCII characters using an internal controller that handles refresh and font generation. Connecting its 8-bit bus (`D0`–`D7`) to Port 1 (`P1.0`–`P1.7`) avoids the external pull-up resistors required on Port 0, while `P2.0`, `P2.1`, and `P2.2` drive `RS`, $R/\overline{W}$, and `E`.

| Pin | Signal | Function |
|---|---|---|
| 1, 2 | `VSS`, `VCC` | Ground (0 V) and +5 V supply |
| 3 | `VEE` | Contrast voltage via a 10 kΩ potentiometer |
| 4 | `RS` | `0` selects command register; `1` selects data register |
| 5 | $R/\overline{W}$ | `0` writes to LCD; `1` reads status or data |
| 6 | `E` | Falling edge latches data on `D0`–`D7` |
| 7–14 | `D0`–`D7` | 8-bit bidirectional command and ASCII data bus |
| 15, 16 | `LED+`, `LED-` | Optional backlight power pins |

![8051 microcontroller connected to a 16x2 HD44780 LCD in 8-bit mode](./images/microcontroller-interfacing-lcd-keyboard-sensors-8051-lcd-16x2-wiring.jpg)

### Command and data write sequence

Every byte sent to the LCD uses the same four-step handshake, differing only in `RS`.

1. **Output byte:** Place the command opcode or ASCII character on `P1` (`D0`–`D7`).
2. **Select register and direction:** Drive `RS = 0` for a command or `RS = 1` for character data, and set $R/\overline{W}$ `= 0` to write.
3. **Latch with `E`:** Pull `E` high, hold briefly, and pull `E` low so the LCD latches the byte on the falling edge.
4. **Wait for completion:** Delay roughly 50 μs for normal instructions (at least 2 ms after `01H`), or poll busy flag `D7` with `RS = 0` and $R/\overline{W}$ `= 1`.

Before writing text, the 8051 sends four initialization commands followed by a cursor address (`80H` starts line 1; `C0H` starts line 2).

| Command | Meaning |
|---|---|
| `38H` | 8-bit interface, 2 display lines, 5×7 dot matrix |
| `0EH` | Display ON, cursor ON (`0CH` hides cursor) |
| `01H` | Clear display and return cursor home |
| `06H` | Auto-increment cursor right after each character |

```asm title="lcd_write.asm"
RS EQU P2.0
RW EQU P2.1
EN EQU P2.2

LCD_CMD:
    MOV   P1, A         ; put command byte on D0-D7
    CLR   RS            ; RS = 0 for command register
    CLR   RW            ; R/W = 0 for write operation
    SETB  EN            ; high pulse on E
    ACALL DELAY_SHORT
    CLR   EN            ; falling edge latches command
    ACALL DELAY_2MS     ; allow LCD to execute
    RET
```

## 4x4 matrix keyboard interfacing

Reading 16 individual push-buttons would consume two full 8051 ports. A 4x4 matrix arranges keys at the intersections of 4 rows (`R0`–`R3`) and 4 columns (`C0`–`C3`), requiring only one 8-bit port (such as `P1` on a dedicated keypad port, or `P3` when `P1` drives the LCD). Output rows connect to the lower nibble (`P1.0`–`P1.3`) and input columns connect to the upper nibble (`P1.4`–`P1.7`), whose internal pull-ups hold columns high (`1`) when idle.

```mermaid
flowchart LR
  A["Ground all rows<br/>(write F0H)"] --> B(["Any col LOW?"])
  B -->|"No"| A
  B -->|"Yes"| C["Wait 20 ms<br/>(debounce)"]
  C --> D(["Still LOW?"])
  D -->|"No"| A
  D -->|"Yes"| E["Pull one row<br/>LOW at a time"]
  E --> F["Decode row & col<br/>from lookup table"]
```

### Scanning and debouncing steps

The 8051 locates a pressed key in five steps.

1. **Confirm release:** Write `F0H` (`1111 0000B`) to ground all rows and keep columns as inputs; wait until `P1` masked with `F0H` reads `F0H`.
2. **Detect key press:** Poll `P1` masked with `F0H` until any column bit drops to `0`, proving a key shorted a grounded row to that column.
3. **Software debouncing:** Mechanical contacts chatter for 5–20 ms after closure. Wait 20 ms and re-read; reject the event if all columns are high again.
4. **Identify row:** Output `FEH`, `FDH`, `FBH`, and `F7H` one by one to pull `R0`, `R1`, `R2`, and `R3` low individually, checking which pattern leaves a column low.
5. **Decode key:** Combine the active row index and zeroed column bit to fetch the character from a 16-entry ROM lookup table using indexed addressing (`MOVC`).

For example, pressing the key at row `R2` (`P1.2`) and column `C1` (`P1.5`) drives `P1.5` low when `P1 = F0H`, yielding `D0H` (`1101 0000B`). During row scanning, `FEH` and `FDH` leave the upper nibble at `F0H`, while `FBH` (`1111 1011B`) again reads `D0H`, uniquely identifying key `(R2, C1)`.

## Sensor interfacing and LM35 example

Sensors convert physical quantities such as temperature, light, or pressure into electrical signals. Before the microcontroller processes a raw sensor signal, **signal conditioning** prepares it through amplification (for millivolt outputs), low-pass RC filtering (to suppress noise), and scaling or level shifting (to match the input range).

| Feature | Analog sensor | Digital sensor |
|---|---|---|
| Output signal | Continuous voltage or current | Discrete logic levels or serial bits |
| 8051 interface | Requires an external ADC | Connects directly to a port pin |
| Conditioning | Amplification, filtering, scaling | Minimal; often a pull-up or comparator |
| Example | LM35, thermistor, LDR | IR obstacle module, DS18B20 |

### LM35 temperature sensor interfacing

The LM35 outputs a linear voltage of `10 mV/°C` with `0 V` at `0 °C`, covering `2 °C` to `150 °C` from a single +5 V supply (negative temperatures need a negative bias rail). Because the 8051 lacks an on-chip ADC, the LM35 output feeds an external 8-bit converter—see [Interfacing ADC, DAC, and Stepper Motor](../microcontroller-interfacing-adc-dac-stepper-motor/) for ADC hardware details and handshaking.

With an 8-bit ADC scaled for a `2.56 V` full-scale span, each digital step equals $2.56\text{ V} / 256 = 10\text{ mV}$, matching the LM35 slope directly:

$$
\text{Digital output} = \frac{V_{\text{out}}}{10\text{ mV}} = T\;(^\circ\text{C})
$$

At `25 °C`, the LM35 produces $25 \times 10\text{ mV} = 250\text{ mV}$, so the ADC returns `25` (`19H`). At `100 °C`, it produces `1.00 V` and returns `100` (`64H`), which the 8051 converts to ASCII digits for the LCD.

:::caution[Common mistake]
Skipping the post-command delay (especially after `01H`) or omitting the high-to-low transition on `E` causes a blank or garbled LCD. Likewise, omitting the 20 ms keypad debounce delay registers a single press as multiple characters.
:::
