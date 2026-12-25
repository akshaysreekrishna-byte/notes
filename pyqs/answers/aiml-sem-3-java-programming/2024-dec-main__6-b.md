**Object Graph in Serialization.** In Java, objects rarely exist in isolation and often hold references to other objects. When `ObjectOutputStream.writeObject()` serializes a root object, it recursively traverses every object reachable through non-`transient` references and writes the entire connected network into the byte stream while preserving shared references. This connected web of objects is called the **object graph**.

```mermaid
flowchart LR
  S["Student Object"] -->|"references"| A["Address Object"]
  S -->|"ObjectOutputStream"| B["Byte Stream (.ser)"]
  A -->|"serialized in graph"| B
  B -->|"ObjectInputStream"| R["Restored Student and Address"]
```

**Why Serializable is required across the graph.** Every class whose objects appear in the reachable object graph must implement the `java.io.Serializable` marker interface. For example, if a `Student` object holds an `Address` reference, both `Student` and `Address` must implement `Serializable`. If any reachable non-`transient` object is not serializable, `writeObject()` fails at runtime with `NotSerializableException`.

**Preventing object variables from being serialized.** When specific fields in a plain `Serializable` object must not be written to the stream—such as passwords, exam PINs, or non-serializable helper references—Java provides three mechanisms:

1. **The `transient` keyword:** Declaring an instance field `transient` instructs `ObjectOutputStream` to skip it completely. During deserialization with `ObjectInputStream.readObject()`, `transient` fields are initialized to their type defaults (`null` for references, `0` for numeric types, `false` for `boolean`).
2. **The `static` modifier:** Because `static` variables belong to the class rather than any object instance, serialization ignores them automatically; after deserialization, they reflect the current class value in the receiving JVM.
3. **Custom hooks or `Externalizable`:** Defining `private void writeObject(ObjectOutputStream out)` or implementing `Externalizable` lets the programmer explicitly omit or transform selected fields.

**Example.** Here, `Address` is serialized as part of the `Student` object graph, while `examPin` (`transient`) and `college` (`static`) are excluded from the stream.

```java
import java.io.*;

class Address implements Serializable {
    private static final long serialVersionUID = 1L;
    String city;

    Address(String city) {
        this.city = city;
    }
}

class Student implements Serializable {
    private static final long serialVersionUID = 1L;
    int rollNo;
    Address address;              // Serialized as part of the object graph
    transient String examPin;     // Excluded from serialization (restored as null)
    static String college = "OU"; // Belongs to class; not serialized

    Student(int rollNo, Address address, String examPin) {
        this.rollNo = rollNo;
        this.address = address;
        this.examPin = examPin;
    }
}
```

**Conclusion.** Thus, serialization saves the entire reachable object graph automatically, while `transient` (and `static`) exclude sensitive or non-serializable variables from the byte stream.
