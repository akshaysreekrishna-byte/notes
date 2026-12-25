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
