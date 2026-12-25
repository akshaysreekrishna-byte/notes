The **Delegation Event Model** is Java's event-handling mechanism in which an **event source** creates an **event object** when its state changes and delegates processing to registered **event listeners** through callback methods.

In plain words, components never poll or pass unhandled events up a container chain. Instead, a listener registers with a source beforehand—such as calling `addActionListener` on a `Button`—so the runtime invokes its `actionPerformed` method directly when a user interacts with that component.
