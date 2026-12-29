---
title: "PYQs: Unit 4: AWT GUI, Event Handling, Applets, and JDBC"
---

Questions are grouped by marks. Click a question to see its answer.

## Medium answer (4 to 7 marks)

<details>
<summary>

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Explain event delegation model with an example.

</summary>

The **Delegation Event Model**, introduced in Java 1.1, is the standard event-handling mechanism in AWT and Swing. Earlier Java 1.0 dispatched events up a hierarchy of parent containers, forcing components to inspect and forward events they did not use. The delegation model replaces that chain by allowing an event source to notify only the objects that explicitly register to receive its events. This decouples user-interface presentation from application logic and prevents wasted CPU cycles on unhandled interactions.

**Core Participants**

Every interaction in `java.awt.event` involves three collaborating components:

- **Event Source:** An object, such as a `Button`, `TextField`, or `Frame`, whose state change triggers an event. It exposes `addTypeListener()` and `removeTypeListener()` methods for listener management.
- **Event Object:** An instance descending from `java.util.EventObject` through `java.awt.AWTEvent`—such as `ActionEvent`, `MouseEvent`, or `KeyEvent`—that encapsulates details including the source reference, timestamp, or coordinates.
- **Event Listener:** An object implementing a listener interface (extending `java.util.EventListener`, such as `ActionListener` or `MouseListener`) whose callback method executes upon notification.

```mermaid
flowchart LR
    U["User Action"] --> S["Event Source"]
    S -->|"creates"| E["Event Object"]
    S -->|"notifies"| L["Registered Listener"]
    L -->|"runs"| C["Callback Method"]
```

**How Delegation Works**

1. **Registration:** The program attaches a listener to a source via `addTypeListener(listener)`. Multiple listeners may subscribe to the same source.
2. **Event Generation:** A user gesture, such as clicking a button or pressing a key, alters the source's state.
3. **Dispatch:** The runtime builds an event object and invokes the matching callback on every registered listener.
4. **Cleanup:** Unneeded listeners are detached with `removeTypeListener(listener)`.

**Example**

```java
import java.awt.*;
import java.awt.event.*;

public class ButtonEventDemo extends Frame implements ActionListener {
    private final Label status = new Label("Waiting for click");

    public ButtonEventDemo() {
        setLayout(new FlowLayout());
        Button clickBtn = new Button("Click Me");
        clickBtn.addActionListener(this);

        add(clickBtn);
        add(status);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });

        setSize(280, 140);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        status.setText("Button clicked: " + e.getActionCommand());
    }

    public static void main(String[] args) {
        new ButtonEventDemo();
    }
}
```

In this example, `clickBtn` is the event source, `ActionEvent` is the event object, and the `ButtonEventDemo` instance is the registered `ActionListener` whose `actionPerformed()` callback updates the label. For multi-method interfaces like `WindowListener`, adapter classes such as `WindowAdapter` avoid writing empty stub methods. Overall, the Delegation Event Model keeps GUI code modular, responsive, and easy to maintain.

</details>

<details>
<summary>

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to create a menu bar with File -> New, Open, Exit and show message on selecting each item.

</summary>

The following Swing program builds a `JFrame` containing a `JMenuBar` with a `File` menu (`New`, `Open`, and `Exit` items). Selecting any item displays a corresponding message using `JOptionPane.showMessageDialog` and updates a status label.

```java
import java.awt.BorderLayout;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JMenu;
import javax.swing.JMenuBar;
import javax.swing.JMenuItem;
import javax.swing.JOptionPane;
import javax.swing.SwingConstants;
import javax.swing.SwingUtilities;

public class FileMenuDemo extends JFrame implements ActionListener {
    private final JMenuItem newItem;
    private final JMenuItem openItem;
    private final JMenuItem exitItem;
    private final JLabel statusLabel;

    public FileMenuDemo() {
        super("Menu Bar Demo");
        setLayout(new BorderLayout());

        JMenuBar menuBar = new JMenuBar();
        JMenu fileMenu = new JMenu("File");

        newItem = new JMenuItem("New");
        openItem = new JMenuItem("Open");
        exitItem = new JMenuItem("Exit");

        newItem.addActionListener(this);
        openItem.addActionListener(this);
        exitItem.addActionListener(this);

        fileMenu.add(newItem);
        fileMenu.add(openItem);
        fileMenu.addSeparator();
        fileMenu.add(exitItem);
        menuBar.add(fileMenu);
        setJMenuBar(menuBar);

        statusLabel = new JLabel("Select an item from the File menu", SwingConstants.CENTER);
        add(statusLabel, BorderLayout.CENTER);

        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(360, 220);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        Object source = e.getSource();
        if (source == newItem) {
            statusLabel.setText("New selected");
            JOptionPane.showMessageDialog(this, "New file created.");
        } else if (source == openItem) {
            statusLabel.setText("Open selected");
            JOptionPane.showMessageDialog(this, "Open file selected.");
        } else if (source == exitItem) {
            statusLabel.setText("Exiting application");
            JOptionPane.showMessageDialog(this, "Exiting application.");
            dispose();
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(FileMenuDemo::new);
    }
}
```

**How the Program Works**

1. **Thread-safe startup:** `main()` calls `SwingUtilities.invokeLater(FileMenuDemo::new)` so every Swing widget is constructed on the Event Dispatch Thread, preventing thread-safety glitches during user-interface initialization.
2. **Frame and menu hierarchy:** Inside the constructor, `JFrame` sets a `BorderLayout` and configures `EXIT_ON_CLOSE` so closing the window terminates the JVM. A `JMenuBar` is created and attached to the frame using `setJMenuBar(menuBar)` rather than `add()`, placing it in the dedicated header area above the content pane. A `JMenu` labeled `"File"` holds three `JMenuItem` objects (`newItem`, `openItem`, `exitItem`), with `fileMenu.addSeparator()` inserting a visual divider before `Exit`.
3. **Listener registration:** Following the Delegation Event Model, each `JMenuItem` acts as an event source. Calling `addActionListener(this)` registers the `FileMenuDemo` instance as the `ActionListener` for all three items, while `statusLabel` is centered inside the frame to reflect the latest selection.
4. **Event handling trace:** Clicking any menu item fires an `ActionEvent` and invokes `actionPerformed(ActionEvent e)`. Comparing `e.getSource()` against each `JMenuItem` reference identifies the selected item:
   - Selecting **New** updates `statusLabel` to `"New selected"` and displays a modal message box `"New file created."` via `JOptionPane.showMessageDialog`.
   - Selecting **Open** updates `statusLabel` to `"Open selected"` and displays `"Open file selected."`.
   - Selecting **Exit** displays `"Exiting application."` and calls `dispose()` to release window resources and end the program.

</details>

<details>
<summary>

**Q7(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Create a GUI calculator using GridLayout that performs basic arithmetic operations on numbers 0-5 such as add, multiply and divide. Use event listeners for button clicks and display the result in a text field.

</summary>

The calculator extends AWT `Frame` to create a top-level window, displays input and results in a `TextField`, arranges the keypad with `GridLayout`, and processes button clicks through `ActionListener`.

```java
import java.awt.BorderLayout;
import java.awt.Button;
import java.awt.Frame;
import java.awt.GridLayout;
import java.awt.Panel;
import java.awt.TextField;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;

public class CalculatorApp extends Frame implements ActionListener {
    private final TextField display = new TextField("0");
    private double firstOperand = 0;
    private String pendingOperator = "";
    private boolean startNewInput = true;

    public CalculatorApp() {
        super("GridLayout Calculator");
        setLayout(new BorderLayout(6, 6));

        display.setEditable(false);
        add(display, BorderLayout.NORTH);

        Panel buttonPanel = new Panel(new GridLayout(4, 3, 5, 5));
        String[] labels = {
            "0", "1", "2",
            "3", "4", "5",
            "+", "-", "*",
            "/", "=", "C"
        };

        for (String label : labels) {
            Button btn = new Button(label);
            btn.addActionListener(this);
            buttonPanel.add(btn);
        }
        add(buttonPanel, BorderLayout.CENTER);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });

        setSize(280, 320);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        String cmd = e.getActionCommand();

        if (display.getText().startsWith("Error") && !cmd.equals("C")) {
            display.setText("0");
            firstOperand = 0;
            pendingOperator = "";
            startNewInput = true;
        }

        if (cmd.charAt(0) >= '0' && cmd.charAt(0) <= '5') {
            if (startNewInput || display.getText().equals("0")) {
                display.setText(cmd);
                startNewInput = false;
            } else {
                display.setText(display.getText() + cmd);
            }
        } else if (cmd.equals("C")) {
            display.setText("0");
            firstOperand = 0;
            pendingOperator = "";
            startNewInput = true;
        } else if (cmd.equals("=")) {
            if (!pendingOperator.isEmpty()) {
                double secondOperand = Double.parseDouble(display.getText());
                calculateResult(secondOperand);
                pendingOperator = "";
                startNewInput = true;
            }
        } else {
            firstOperand = Double.parseDouble(display.getText());
            pendingOperator = cmd;
            startNewInput = true;
        }
    }

    private void calculateResult(double secondOperand) {
        double result;
        switch (pendingOperator) {
            case "+":
                result = firstOperand + secondOperand;
                break;
            case "-":
                result = firstOperand - secondOperand;
                break;
            case "*":
                result = firstOperand * secondOperand;
                break;
            case "/":
                if (secondOperand == 0) {
                    display.setText("Error: Divide by 0");
                    return;
                }
                result = firstOperand / secondOperand;
                break;
            default:
                return;
        }
        display.setText(String.valueOf(result));
    }

    public static void main(String[] args) {
        new CalculatorApp();
    }
}
```

**Frame and display setup.** The constructor sets `BorderLayout` on the `Frame` and places a non-editable `TextField` in `BorderLayout.NORTH` so users cannot type invalid characters directly. A `WindowAdapter` anonymous inner class overrides `windowClosing` to call `dispose()` when the close button is clicked.

**GridLayout keypad.** A `Panel` configured with `new GridLayout(4, 3, 5, 5)` sits in `BorderLayout.CENTER`. It arranges twelve equally sized cells—digits `0` through `5`, the four operators (`+`, `-`, `*`, `/`), equals (`=`), and clear (`C`)—with five-pixel horizontal and vertical gaps.

**Event listener registration.** Every `Button` registers `this` via `addActionListener(this)` under the Delegation Event Model. When clicked, the button fires an `ActionEvent` carrying its label to `actionPerformed(ActionEvent e)`.

**Execution trace.** Suppose the user clicks `4`, `*`, `5`, and `=`. Clicking `4` writes `"4"` into `display` and clears `startNewInput`. Clicking `*` parses `firstOperand` as `4.0`, stores `"*"` in `pendingOperator`, and sets `startNewInput` to `true`. Clicking `5` replaces the text with `"5"`. Clicking `=` reads `secondOperand` as `5.0`, calls `calculateResult`, multiplies the two values, and updates `display` to `"20.0"`. Dividing by `0` shows `"Error: Divide by 0"` instead of throwing an exception or displaying `Infinity`.

**Conclusion.** Nesting a `GridLayout` panel inside a `BorderLayout` frame keeps the output field full-width while scaling all twelve calculator buttons uniformly when the window resizes.

</details>

<details>
<summary>

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Why are the Layout managers important in GUI development. Describe all of the Layout managers used in swing development.

</summary>

**Importance of Layout Managers**

Hardcoding pixel coordinates with `setBounds()` breaks a GUI whenever a user resizes the window, switches screen resolution, or runs on an OS with different font metrics and native borders. **Layout managers** solve this by querying each child's preferred and minimum sizes at runtime and recalculating positions automatically on resize, ensuring portable alignment without manual coordinate math.

**Layout Managers Used in Swing Development**

Swing (`javax.swing`) supports the standard `java.awt` layout managers alongside Swing-specific managers in `javax.swing`:

- **`FlowLayout`:** Arranges components left-to-right in wrapping rows, honoring each child's preferred size and alignment (`LEFT`, `CENTER`, `RIGHT`); default for `JPanel`.
- **`BorderLayout`:** Divides a container into five regions (`NORTH`, `SOUTH`, `EAST`, `WEST`, `CENTER`), holding one component per region while `CENTER` stretches to fill remaining space; default for `JFrame` and `JDialog` content panes.
- **`GridLayout`:** Arranges components in a uniform `rows` by `cols` matrix where every cell has identical width and height regardless of preferred size.
- **`CardLayout`:** Stacks panels in one region so only one card shows at a time, switching via `show()`, `next()`, or `previous()`.
- **`GridBagLayout`:** Places components on a flexible grid using `GridBagConstraints`, allowing cells to span multiple rows or columns and expand unevenly via weights.
- **`BoxLayout`:** A Swing manager that aligns widgets along one axis (`X_AXIS` or `Y_AXIS`) without wrapping lines.
- **`GroupLayout` and `SpringLayout`:** `GroupLayout` arranges widgets hierarchically along horizontal and vertical axes (common in GUI builders), while `SpringLayout` binds explicit edge-to-edge distance constraints between components.
- **`OverlayLayout`:** Stacks components along the z-axis directly on top of one another using alignment points.

**Combining Layouts**

Real Swing windows typically nest containers: a `JFrame` keeps `BorderLayout` for overall structure while placing a `JPanel` with `FlowLayout` in `NORTH` for toolbar controls. Choosing the right manager keeps Swing interfaces adaptable across screen sizes and platforms.

</details>

## Short answer (1 to 3 marks)

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the delegation event model?

</summary>

The **Delegation Event Model** is Java's event-handling mechanism in which an **event source** creates an **event object** when its state changes and delegates processing to registered **event listeners** through callback methods.

In plain words, components never poll or pass unhandled events up a container chain. Instead, a listener registers with a source beforehand—such as calling `addActionListener` on a `Button`—so the runtime invokes its `actionPerformed` method directly when a user interacts with that component.

</details>

<details>
<summary>

**Q3** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

What do adapter classes do?

</summary>

An **adapter class** in `java.awt.event` is an abstract helper class that implements a multi-method event listener interface using empty method bodies.

Adapter classes exist so programmers do not have to write empty stub definitions for unused interface methods. You extend the adapter—typically as an anonymous inner class—and override only the callback methods your application needs. For example, extending `WindowAdapter` lets you override only `windowClosing` instead of implementing all seven methods declared in `WindowListener`.

</details>
