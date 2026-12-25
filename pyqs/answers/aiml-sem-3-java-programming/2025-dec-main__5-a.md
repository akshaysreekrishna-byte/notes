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
