---
title: "Delegation Event Model, Listeners, and Adapter Classes"
description: "How Java's Delegation Event Model connects event sources, event objects, listener interfaces, and adapter classes in AWT."
---

Early Java 1.0 dispatched user interactions up a chain of parent containers, forcing components to inspect and forward events they did not handle. Java 1.1 replaced that polling hierarchy with the **Delegation Event Model**, where an AWT component from [AWT Hierarchy, Layout Managers, Menus, and MVC](../awt-hierarchy-layouts-and-mvc/) sends notifications directly to objects that subscribe to them. This design decouples user-interface appearance from application logic and avoids wasting CPU cycles on unhandled events.

:::note[Definition]
In the **Delegation Event Model**, an **event source** generates an **event object** when its state changes and delegates processing to one or more registered **event listeners** by invoking their callback methods.
:::

## How the delegation flow works

Every event-driven interaction relies on three collaborating participants inside `java.awt.event`. A listener must register with a source before any notification can happen, and multiple listeners can subscribe to the same source at once.

```mermaid
flowchart LR
    U["User Action"] --> S["Event Source"]
    S -->|"creates"| E["Event Object"]
    S -->|"notifies"| L["Registered Listener"]
    L -->|"runs"| C["Callback Method"]
```

The runtime processes each interaction in a predictable four-step sequence from registration to handler execution.

1. **Registration:** The program attaches a listener object to a component by calling a method of the form `addTypeListener(listener)`, such as `button.addActionListener(handler)`.
2. **Event generation:** A user action, such as clicking a mouse button or pressing a key, changes the state of the event source.
3. **Object creation and dispatch:** The JVM constructs an event object carrying details such as timestamps and coordinates, then calls the matching method on every registered listener.
4. **Handling and cleanup:** The listener runs its callback logic, and if a listener is no longer needed, the program unregisters it with `removeTypeListener(listener)`.

## Event classes and listener interfaces

All AWT event classes descend from `java.util.EventObject` through `java.awt.AWTEvent`, and each pairs with one or more listener interfaces extending `java.util.EventListener`. For Swing-specific components and event handling nuances, see [Exploring Swing: Labels, Text Fields, and Buttons](../../unit-5/swing-overview-and-basic-controls/).

| Event Class | Listener Interface | Key Callback Methods | Triggering Action |
|---|---|---|---|
| `ActionEvent` | `ActionListener` | `actionPerformed(ActionEvent)` | Button click, menu item selection, or Enter in `TextField` |
| `MouseEvent` | `MouseListener` | `mouseClicked`, `mousePressed`, `mouseReleased`, `mouseEntered`, `mouseExited` | Button clicks and cursor entry or exit |
| `MouseEvent` | `MouseMotionListener` | `mouseMoved`, `mouseDragged` | Cursor movement and dragging with a button held |
| `KeyEvent` | `KeyListener` | `keyPressed`, `keyReleased`, `keyTyped` | Physical key transitions and typed Unicode characters |
| `ItemEvent` | `ItemListener` | `itemStateChanged(ItemEvent)` | Selection toggle in a `Checkbox`, `Choice`, or `List` |
| `WindowEvent` | `WindowListener` | `windowOpened`, `windowClosing`, `windowClosed`, `windowActivated` | Opening, closing, minimizing, or activating a `Frame` |
| `FocusEvent` | `FocusListener` | `focusGained`, `focusLost` | Component gaining or losing keyboard input focus |

Notice that `WindowListener` declares seven methods in total, adding `windowDeactivated`, `windowIconified`, and `windowDeiconified` to the four shown above. Selecting the right interface matters because `MouseListener` ignores cursor motion, while `MouseMotionListener` reports continuous `getX()` and `getY()` updates.

## Handling mouse and keyboard events

When handling both mouse clicks and keystrokes on a `Frame`, the listener must register separately for each event family. Calling `requestFocusInWindow()` ensures the frame receives keyboard events immediately when opened.

```java title="MouseAndKeyDemo.java"
import java.awt.*;
import java.awt.event.*;

public class MouseAndKeyDemo extends Frame implements MouseListener, KeyListener {
    private final Label status = new Label("Click or type inside the window");

    public MouseAndKeyDemo() {
        setLayout(new BorderLayout());
        add(status, BorderLayout.SOUTH);
        addMouseListener(this);
        addKeyListener(this);
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });
        setSize(360, 220);
        setVisible(true);
        requestFocusInWindow();
    }

    @Override
    public void mouseClicked(MouseEvent e) {
        status.setText("Clicked at (" + e.getX() + ", " + e.getY() + ")");
    }

    @Override public void mousePressed(MouseEvent e) {}
    @Override public void mouseReleased(MouseEvent e) {}
    @Override public void mouseEntered(MouseEvent e) {}
    @Override public void mouseExited(MouseEvent e) {}

    @Override
    public void keyTyped(KeyEvent e) {
        status.setText("Typed character: " + e.getKeyChar());
    }

    @Override public void keyPressed(KeyEvent e) {}
    @Override public void keyReleased(KeyEvent e) {}

    public static void main(String[] args) {
        new MouseAndKeyDemo();
    }
}
```

Implementing `MouseListener` and `KeyListener` directly forces the class to define six empty stub methods alongside the two handlers it actually uses. Repeating empty bodies clutters application code and makes intent harder to read.

## Adapter classes and simplifying listeners

Java provides **adapter classes** in `java.awt.event` to eliminate empty stub methods for multi-method listener interfaces. Each adapter is an abstract class that implements its matching interface with empty method bodies, so a subclass only overrides the callbacks it needs.

| Adapter Class | Interface Implemented | Typical Overridden Method |
|---|---|---|
| `MouseAdapter` | `MouseListener` | `mouseClicked(MouseEvent)` |
| `MouseMotionAdapter` | `MouseMotionListener` | `mouseDragged(MouseEvent)` |
| `KeyAdapter` | `KeyListener` | `keyPressed(KeyEvent)` |
| `WindowAdapter` | `WindowListener` | `windowClosing(WindowEvent)` |

Single-method interfaces such as `ActionListener` and `ItemListener` have no adapter class because they already contain only one method. Extending an adapter works smoothly with anonymous inner classes when each component needs short, focused behavior.

```java title="AdapterDragDemo.java"
import java.awt.*;
import java.awt.event.*;

public class AdapterDragDemo extends Frame {
    private final Label coords = new Label("Drag mouse across the frame");

    public AdapterDragDemo() {
        add(coords, BorderLayout.NORTH);
        addMouseMotionListener(new MouseMotionAdapter() {
            @Override
            public void mouseDragged(MouseEvent e) {
                coords.setText("Dragging at x=" + e.getX() + ", y=" + e.getY());
            }
        });
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });
        setSize(340, 200);
        setVisible(true);
    }

    public static void main(String[] args) {
        new AdapterDragDemo();
    }
}
```

Because Java does not support multiple class inheritance, a class that already extends `Frame` cannot also extend `WindowAdapter` directly. Using an anonymous inner class or a dedicated helper class avoids that limitation cleanly.

:::caution[Common mistake]
Students frequently lose marks by forgetting `@Override` when subclassing an adapter and misspelling a method name such as `mouseClick`, which compiles cleanly yet never runs. Another common error is implementing `WindowListener` without registering `addWindowListener(this)` or omitting `dispose()` inside `windowClosing()`, leaving the window unresponsive to the close button.
:::

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 6 question(s)</summary>

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Explain event delegation model with an example.

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to create a menu bar with File -> New, Open, Exit and show message on selecting each item.

**Q7(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Create a GUI calculator using GridLayout that performs basic arithmetic operations on numbers 0-5 such as add, multiply and divide. Use event listeners for button clicks and display the result in a text field.

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Why are the Layout managers important in GUI development. Describe all of the Layout managers used in swing development.

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the delegation event model?

**Q3** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

What do adapter classes do?

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
