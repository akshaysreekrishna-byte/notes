An **inner class** is a non-static class declared inside an enclosing (outer) class, holding an implicit reference to an instance of that outer class. In Java, nested types also include `static` nested classes, while inner classes comprise member inner, local inner, and anonymous inner classes.

**Uses of inner classes.**

- **Logical grouping:** Helper classes that belong strictly to one outer class stay packaged inside it, keeping the design modular and easy to navigate.
- **Direct access to `private` members:** A member inner class can read and modify every field and method of its enclosing object, even `private` ones, without exposing extra public methods.
- **Restricted visibility:** Declaring an inner class `private` hides internal helper logic from outside code, strengthening encapsulation.
- **Concise inline callbacks:** Local and anonymous inner classes let a program implement an interface or extend a class inline inside a method, such as a one-off `Runnable` task or event handler.

**How it works.** To instantiate a member inner class from static or external code, you first create an outer object and then invoke `outer.new Inner()`. Inside the inner class, outer instance members are accessed directly by name.

```java
public class OuterDemo {
    private String label = "Sensor";

    class Reader {
        void read() {
            System.out.println("Reading " + label);
        }
    }

    public static void main(String[] args) {
        OuterDemo outer = new OuterDemo();
        OuterDemo.Reader reader = outer.new Reader();
        reader.read();

        Runnable task = new Runnable() {
            public void run() {
                System.out.println("Anonymous task");
            }
        };
        task.run();
    }
}
```

Here `Reader` accesses the `private` field `label` of `OuterDemo` directly, and `task` uses an anonymous inner class to define `run()` inline.
