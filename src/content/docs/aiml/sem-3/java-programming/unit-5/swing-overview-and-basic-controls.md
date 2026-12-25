---
title: "Exploring Swing: Labels, Text Fields, and Buttons"
description: "Swing's lightweight MVC delegate architecture, event handling, and core controls: JLabel, ImageIcon, JTextField, JButton, JToggleButton, JCheckBox, and JRadioButton."
---

**Swing** (`javax.swing`) is Java's lightweight GUI toolkit built on top of [AWT](../../unit-4/awt-hierarchy-layouts-and-mvc/). While AWT relies on operating-system native peers that vary across platforms, Swing draws its controls directly in Java so windows behave and render consistently everywhere.

:::note[Definition]
A **lightweight component** is a GUI widget written entirely in Java with no native operating-system peer; it renders onto its top-level container using Java 2D graphics.
:::

## Swing Foundations and Modified MVC

All Swing controls such as labels, text fields, and buttons inherit from `JComponent`, which extends AWT's `Container`. Only top-level windows (`JFrame`, `JDialog`, and `JApplet`) keep a native peer to interact with the host window manager, while every widget placed inside them is lightweight.

Because Swing paints its own widgets instead of delegating to OS controls, it supports a **Pluggable Look-and-Feel (PL&F)**. Calling `UIManager.setLookAndFeel(...)` switches the visual theme (such as Metal, Nimbus, or the native OS style) at runtime without changing application logic.

Swing also adapts classical MVC architecture into a **model-delegate** (modified MVC) design. Because mouse and keyboard interactions depend closely on how a widget is drawn, Swing merges the View and Controller into one **UI delegate** (`ComponentUI`) while keeping state in a separate **Model** object (such as `ButtonModel` or `Document`).

```mermaid
flowchart LR
    U["User Input"] --> D["UI Delegate (View + Controller)"]
    D -->|"Updates state"| M["Model (Data & State)"]
    M -->|"Notifies change"| D
    D -->|"Paints widget"| S["Screen Canvas"]
```

Event handling in Swing follows the [delegation event model](../../unit-4/delegation-event-model-and-adapters/). Button clicks and pressing Enter in a text field fire `ActionEvent` to an `ActionListener`, whereas toggling a two-state button or checkbox fires `ItemEvent` to an `ItemListener`.

## JLabel and ImageIcon

`JLabel` displays short non-editable text, an icon, or both inside a container without generating user input events. To attach graphics, Swing provides `ImageIcon`, which implements the `Icon` interface and loads an image from a file path, URL, or `Image` object.

You can control how text and icons sit inside a `JLabel` using constants from `SwingConstants`:

- **Content alignment:** `setHorizontalAlignment(...)` and `setVerticalAlignment(...)` position the label's combined text and icon using `SwingConstants` such as `CENTER` or `LEFT`.
- **Text-to-icon placement:** `setHorizontalTextPosition(...)` and `setVerticalTextPosition(...)` place the text relative to the `ImageIcon`, such as placing caption text below or to the right of an icon.

## JTextField for Single-Line Input

`JTextField` captures a single line of editable text and stores its characters in a `PlainDocument` model. Constructing `new JTextField(15)` hints at a preferred width of roughly 15 columns, which layout managers use when sizing the form.

Applications interact with a `JTextField` through three core operations:

- **Reading and updating text:** `getText()` returns the current string, while `setText(String text)` replaces the field's contents programmatically.
- **Controlling edits:** `setEditable(false)` displays read-only text that the user can still highlight and copy.
- **Handling submission:** Pressing the Enter key inside a focused `JTextField` fires an `ActionEvent` to any registered `ActionListener`.

## Swing Buttons and ButtonGroup

Swing's clickable controls extend `AbstractButton`, so they all share `setText()`, `setIcon()`, `addActionListener()`, and `addItemListener()`. Each subclass serves a distinct interaction pattern:

- **`JButton`:** acts as a standard push button that triggers a one-shot action when clicked and fires an `ActionEvent`.
- **`JToggleButton`:** stays latched in a pressed or unpressed state on each click, reporting `isSelected()` and firing both `ItemEvent` and `ActionEvent`.
- **`JCheckBox`:** extends `JToggleButton` as a labeled checkable box for independent options where users may select zero, one, or many choices.
- **`JRadioButton`:** extends `JToggleButton` as a circular option button meant for mutually exclusive selection when paired with a `ButtonGroup`.

Adding multiple `JRadioButton` instances to a single `ButtonGroup` enforces mutual exclusion automatically: selecting one button deselects the rest. Remember that `ButtonGroup` is purely logical and has no visual representation, so each button must still be added individually to a panel or frame.

## JCheckBox vs JRadioButton

Although both controls track a boolean selected state and fire `ItemEvent`, they communicate opposite selection rules to users.

| Feature | JCheckBox | JRadioButton |
|---|---|---|
| Selection rule | Independent (zero, one, or many) | Mutually exclusive (one per group) |
| Visual shape | Square box with check mark | Circular button with inner dot |
| `ButtonGroup` role | Optional; rarely grouped | Required for mutual exclusion |
| Deselecting on click | Clicking a checked box unchecks it | Clicking an active button keeps it selected |
| Typical use case | Enabling optional features (Bold, Italic) | Choosing one option (Small, Medium, Large) |

## Complete Runnable Swing Example

The following program assembles a `JLabel` with an `ImageIcon`, a `JTextField`, a `JToggleButton`, a `JCheckBox`, two grouped `JRadioButton` controls, and a `JButton` on the Event Dispatch Thread. Multi-item lists and scrollable panes are covered next in [Swing containers, lists, and combo boxes](../swing-containers-lists-and-combos/).

```java title="SwingControlsDemo.java"
import java.awt.FlowLayout;
import java.awt.event.ActionListener;
import javax.swing.ButtonGroup;
import javax.swing.ImageIcon;
import javax.swing.JButton;
import javax.swing.JCheckBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JRadioButton;
import javax.swing.JTextField;
import javax.swing.JToggleButton;
import javax.swing.SwingConstants;
import javax.swing.SwingUtilities;

public class SwingControlsDemo {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> createAndShowGui());
    }

    private static void createAndShowGui() {
        JFrame frame = new JFrame("Swing Basic Controls");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLayout(new FlowLayout(FlowLayout.LEFT, 10, 10));

        ImageIcon icon = new ImageIcon("user.png");
        JLabel nameLabel = new JLabel("Name:", icon, SwingConstants.LEFT);
        nameLabel.setHorizontalTextPosition(SwingConstants.RIGHT);

        JTextField nameField = new JTextField(12);
        JToggleButton themeToggle = new JToggleButton("Dark Mode");
        JCheckBox notifyBox = new JCheckBox("Email alerts", true);

        JRadioButton bTechBtn = new JRadioButton("B.Tech", true);
        JRadioButton mTechBtn = new JRadioButton("M.Tech");
        ButtonGroup degreeGroup = new ButtonGroup();
        degreeGroup.add(bTechBtn);
        degreeGroup.add(mTechBtn);

        JButton submitBtn = new JButton("Submit");
        JLabel statusLabel = new JLabel("Ready");

        themeToggle.addItemListener(e ->
            statusLabel.setText(themeToggle.isSelected() ? "Dark Mode ON" : "Dark Mode OFF")
        );

        ActionListener submitAction = e -> {
            String name = nameField.getText().trim();
            String degree = bTechBtn.isSelected() ? "B.Tech" : "M.Tech";
            String alerts = notifyBox.isSelected() ? "Alerts ON" : "Alerts OFF";
            statusLabel.setText((name.isEmpty() ? "Guest" : name) + " | " + degree + " | " + alerts);
        };

        nameField.addActionListener(submitAction);
        submitBtn.addActionListener(submitAction);

        frame.add(nameLabel);
        frame.add(nameField);
        frame.add(themeToggle);
        frame.add(notifyBox);
        frame.add(bTechBtn);
        frame.add(mTechBtn);
        frame.add(submitBtn);
        frame.add(statusLabel);

        frame.setSize(480, 180);
        frame.setVisible(true);
    }
}
```

:::caution[Common mistake]
Calling `frame.add(degreeGroup)` fails to compile because `ButtonGroup` does not extend `Component`. Likewise, creating `JRadioButton` controls without adding them to a `ButtonGroup` lets the user select all of them simultaneously.
:::

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 5 question(s)</summary>

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using java swing GUI, develop a program to form a pattern of series of 5 terms where each term is separated by a comma( ',') from the provided seed and the step/increment values. The 1st term is seed value and any of the next term is the sum of step value and the previous term. The GUI will have a total of 4 components: 2 Text Fields, a Button and a Label which should appear in the same order. The first TextField is meant for entering the seed and the second Text field is for step value. When the button is clicked, the series of the pattern should be displayed in the label. [For Example, seed is 8 and the step is 4, the pattern would look like as: 8, 12, 16, 20, 24]

**Q7(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

What is MVC architecture? How does Java swing make use of it?

**Q8(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

What type of event handling mechanism is used by Swing, explain in detail.

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What do you understand about the MVC pattern applicable to java swing GUI models

**Q4** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

What is the difference between a checkbox and a radio button?

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
