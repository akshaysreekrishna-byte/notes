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
