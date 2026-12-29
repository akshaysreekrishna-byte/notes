---
title: "PYQs: Unit 5: Swing Components and Java Servlets"
---

Questions are grouped by marks. Click a question to see its answer.

## Medium answer (4 to 7 marks)

<details>
<summary>

**Q7(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

What is MVC architecture? How does Java swing make use of it?

</summary>

**Model-View-Controller (MVC)** is a software architecture pattern that divides a graphical user interface into three independent layers so data, display, and input handling can change without breaking one another.

**Three layers of classical MVC.**
- **Model:** stores the application's state and business rules without depending on GUI classes, and notifies observers whenever data changes.
- **View:** presents the model's current state visually on screen using containers and controls.
- **Controller:** captures user gestures such as clicks or keystrokes, validates input, and updates the model.

**Why Swing modifies MVC.** In desktop widgets, input handling and rendering are tightly coupled because mouse hits and text cursor movement depend directly on how a component is drawn. Keeping the View and Controller in two separate classes creates unnecessary overhead, so Swing combines them into a single **UI delegate** (`ComponentUI`) while keeping component data in a separate **Model** object. This design is called Swing's **model-delegate** (or modified MVC) architecture.

```mermaid
flowchart LR
    U["User Input"] --> D["UI Delegate (View + Controller)"]
    D -->|"Updates state"| M["Model (Data & State)"]
    M -->|"Notifies change"| D
    D -->|"Paints widget"| S["Screen Canvas"]
```

**How Swing uses the model-delegate pattern.**
- **Separate models for data:** Every Swing component delegates its state to a model interface, such as `ButtonModel` for `JButton`, `PlainDocument` for `JTextField`, and `ListModel` (`DefaultListModel`) for `JList`. Multiple views can even share one model object simultaneously.
- **Pluggable Look-and-Feel (PL&F):** Because visual painting lives inside `ComponentUI`, calling `UIManager.setLookAndFeel(...)` swaps the UI delegate at runtime (for example, between Metal, Nimbus, or native OS styles) without altering application state or business logic.

For example, in a `JTextField`, typed characters live inside its `PlainDocument` model, whereas the active UI delegate paints the text box and converts key presses into model edits.

</details>

<details>
<summary>

**Q8(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

What type of event handling mechanism is used by Swing, explain in detail.

</summary>

Java Swing uses the **Delegation Event Model** (defined in `java.awt.event` and extended for Swing controls in `javax.swing.event`) to process user interactions.

**What the Delegation Event Model is.** In this model, an **event source** (such as a `JButton`, `JTextField`, or `JCheckBox`) detects a state change, creates an **event object** describing what happened, and dispatches it directly to every registered **event listener** by calling its callback method.

**Why Swing uses it.** Early Java 1.0 propagated events upward through a chain of parent containers, forcing components to inspect and forward events they did not need. Direct delegation removes that polling overhead, sends events only to interested listeners, and cleanly separates GUI layout from application logic.

```mermaid
flowchart LR
    U["User Action"] --> S["Swing Event Source"]
    S -->|"creates"| E["Event Object"]
    S -->|"notifies"| L["Registered Listener"]
    L -->|"executes"| C["Callback Method"]
```

**How event handling works in four steps.**
1. **Listener registration:** A handler subscribes to a source using `addTypeListener(listener)`, such as `submitBtn.addActionListener(handler)` or `list.addListSelectionListener(handler)`. Multiple listeners can register on the same source.
2. **Event generation:** A user action—clicking a `JButton`, pressing Enter in a `JTextField`, or toggling a `JCheckBox`—changes the component's state.
3. **Object creation and dispatch:** Swing instantiates an event object carrying interaction details (such as `ActionEvent`, `ItemEvent`, or `ListSelectionEvent`) and delivers it on the Event Dispatch Thread to all registered listeners.
4. **Callback execution and removal:** Each listener runs its callback (`actionPerformed()`, `itemStateChanged()`, or `valueChanged()`). Multi-method interfaces like `MouseListener` and `KeyListener` pair with **adapter classes** (`MouseAdapter`, `KeyAdapter`) so code overrides only needed methods. Listeners can unsubscribe anytime with `removeTypeListener(listener)`.

For example, attaching an `ActionListener` to a `JButton` runs `actionPerformed(ActionEvent e)` on each click, whereas a `JCheckBox` notifies an `ItemListener` through `itemStateChanged(ItemEvent e)`.

</details>

<details>
<summary>

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using java swing GUI, develop a program to form a pattern of series of 5 terms where each term is separated by a comma( ',') from the provided seed and the step/increment values. The 1st term is seed value and any of the next term is the sum of step value and the previous term. The GUI will have a total of 4 components: 2 Text Fields, a Button and a Label which should appear in the same order. The first TextField is meant for entering the seed and the second Text field is for step value. When the button is clicked, the series of the pattern should be displayed in the label. [For Example, seed is 8 and the step is 4, the pattern would look like as: 8, 12, 16, 20, 24]

</summary>

The Swing application below creates a window containing two `JTextField` inputs, one `JButton`, and one `JLabel` added in that exact order, and updates the label with a five-term arithmetic series when the button is clicked.

```java
import java.awt.FlowLayout;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

public class SeriesPatternGUI {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> createAndShowGui());
    }

    private static void createAndShowGui() {
        JFrame frame = new JFrame("Series Pattern Generator");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLayout(new FlowLayout(FlowLayout.LEFT, 10, 15));

        JTextField seedField = new JTextField(8);
        JTextField stepField = new JTextField(8);
        JButton generateBtn = new JButton("Generate Series");
        JLabel resultLabel = new JLabel("Series output");

        generateBtn.addActionListener(e -> {
            try {
                int seed = Integer.parseInt(seedField.getText().trim());
                int step = Integer.parseInt(stepField.getText().trim());

                StringBuilder series = new StringBuilder();
                int term = seed;
                for (int i = 0; i < 5; i++) {
                    if (i > 0) {
                        series.append(", ");
                    }
                    series.append(term);
                    term += step;
                }
                resultLabel.setText(series.toString());
            } catch (NumberFormatException ex) {
                resultLabel.setText("Enter valid integers");
            }
        });

        frame.add(seedField);
        frame.add(stepField);
        frame.add(generateBtn);
        frame.add(resultLabel);

        frame.setSize(450, 130);
        frame.setVisible(true);
    }
}
```

**GUI initialization and component order.** `SwingUtilities.invokeLater(...)` schedules `createAndShowGui()` on Swing's Event Dispatch Thread so components are built safely. The `JFrame` uses `FlowLayout` to arrange its four components from left to right in the required order: `seedField`, `stepField`, `generateBtn`, and `resultLabel`.

**Event handling and series logic.** Registering an `ActionListener` with `generateBtn.addActionListener(...)` runs the handler whenever the button is clicked. Inside the handler, `getText().trim()` reads both text fields and `Integer.parseInt(...)` converts them to integers. A `for` loop runs five times starting with `term = seed`, appending `", "` before every term after the first, and adding `step` to `term` on each iteration. A `try-catch` block catches `NumberFormatException` if non-numeric input is entered.

**Execution trace.** Suppose the user enters `8` in the first text field and `4` in the second text field, then clicks the button:
- Iteration `i = 0`: appends `8`, then `term` becomes `12`.
- Iteration `i = 1`: appends `", 12"`, then `term` becomes `16`.
- Iteration `i = 2`: appends `", 16"`, then `term` becomes `20`.
- Iteration `i = 3`: appends `", 20"`, then `term` becomes `24`.
- Iteration `i = 4`: appends `", 24"`, then `term` becomes `28`.

Finally, `resultLabel.setText(series.toString())` displays `8, 12, 16, 20, 24` inside the label. Keeping only these four controls on the frame satisfies the exact component-count requirement while handling invalid input cleanly.

</details>

## Short answer (1 to 3 marks)

<details>
<summary>

**Q4** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

What is the difference between a checkbox and a radio button?

</summary>

| Feature | Checkbox (`JCheckBox`) | Radio Button (`JRadioButton`) |
|---|---|---|
| Selection | Zero, one, or many options | One option per `ButtonGroup` |
| Shape | Square box with check mark | Circular button with inner dot |
| Deselection | Clicking again unchecks it | Clicking another option deselects it |
| Use case | Independent feature toggles | Mutually exclusive choices |

Use `JCheckBox` when users can pick multiple independent options, and `JRadioButton` inside a `ButtonGroup` when only one choice is allowed.

</details>

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What do you understand about the MVC pattern applicable to java swing GUI models

</summary>

Java Swing adapts classical MVC into a **model-delegate** (modified MVC) architecture. Because user input depends closely on how a widget is rendered, Swing merges the View and Controller into a single **UI delegate** (`ComponentUI`), while storing component state in a separate **Model** object. When the user interacts with a widget, the UI delegate updates the model, and the model notifies the delegate to repaint. For example, `JTextField` stores its text in a `PlainDocument` model while its UI delegate handles typing and rendering.

</details>
