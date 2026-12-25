**Serialization** converts an object's state into a byte stream for disk storage or network transfer, while deserialization reconstructs the object in memory. **Externalization** is a manual alternative where the programmer explicitly controls which fields are written and read.

**Methods used in serialization.** A class implements the marker interface `java.io.Serializable` (which declares no methods) and uses `ObjectOutputStream.writeObject(Object obj)` and `ObjectInputStream.readObject()`. For custom serialization of `transient` or sensitive fields, the class can define `private void writeObject(ObjectOutputStream out)` and `private void readObject(ObjectInputStream in)`, calling `defaultWriteObject()` and `defaultReadObject()`.

**Methods used in externalization.** A class implements `java.io.Externalizable`, which extends `Serializable` and requires a `public` no-argument constructor. The programmer must override `writeExternal(ObjectOutput out)` and `readExternal(ObjectInput in)` to serialize and deserialize selected fields in matching order.

| Feature | Serialization (`Serializable`) | Externalization (`Externalizable`) |
|---|---|---|
| Interface and methods | Marker interface; uses `writeObject()` and `readObject()` | Subinterface declaring `writeExternal()` and `readExternal()` |
| Mechanism | Automatic object-graph traversal via JVM reflection | Manual field-by-field reading and writing |
| Constructor behavior | Skips class constructor; runs nearest non-`Serializable` superclass no-arg constructor | Requires and calls the class's `public` no-arg constructor before `readExternal()` |
| `transient` keyword | Excluded fields restore to default (`null`, `0`, `false`) | Ignored unless omitted manually in `writeExternal()` |
| Stream overhead | Higher, because full class metadata is saved | Lower when writing only required fields |

Use `Serializable` for standard persistence of full object graphs such as a `Student` referencing an `Address`, and choose `Externalizable` when you need compact binary streams or strict field-level control.
