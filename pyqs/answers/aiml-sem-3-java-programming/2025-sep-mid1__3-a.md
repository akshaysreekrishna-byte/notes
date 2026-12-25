Java implements **run-time polymorphism** through **method overriding** and **dynamic method dispatch** (late binding), allowing one superclass reference to invoke different subclass implementations depending on the object created on the heap.

**1. Method overriding.** A subclass extends a superclass and redefines an inherited instance method with the identical name, parameter list, and compatible (or covariant) return type, without narrowing access visibility. Marking the method with `@Override` lets the compiler verify these rules.

**2. Upcasting to a superclass reference.** A superclass reference variable is assigned a subclass object on the heap, such as `Vehicle v = new Car("Honda")`.

**3. Dynamic method dispatch.** At compile time, the compiler verifies only that the method exists on the superclass type. At run time, the JVM inspects the actual object type on the heap and invokes the subclass override rather than the superclass version.

**4. Scope of dynamic binding.** Only overridable instance methods participate in dynamic dispatch. Instance fields and `static`, `private`, or `final` methods resolve at compile time using the declared reference type.

```mermaid
flowchart TD
    A["Call v.start() on Vehicle reference"] --> B["Compiler checks Vehicle has start()"]
    B --> C{"Is start() overridden in Car?"}
    C -- "Yes" --> D["JVM runs Car.start() at run time"]
    C -- "No" --> E["JVM runs Vehicle.start()"]
```

**Example.**

```java
class Vehicle {
    String brand;

    Vehicle(String brand) {
        this.brand = brand;
    }

    void start() {
        System.out.println(brand + " vehicle starts.");
    }
}

class Car extends Vehicle {
    Car(String brand) {
        super(brand);
    }

    @Override
    void start() {
        System.out.println(brand + " car starts with a key ignition.");
    }
}

class Bike extends Vehicle {
    Bike(String brand) {
        super(brand);
    }

    @Override
    void start() {
        System.out.println(brand + " bike starts with a self-starter.");
    }
}

public class PolymorphismDemo {
    public static void main(String[] args) {
        Vehicle[] fleet = { new Car("Honda"), new Bike("Yamaha") };
        for (Vehicle v : fleet) {
            v.start();
        }
    }
}
```

```text
Honda car starts with a key ignition.
Yamaha bike starts with a self-starter.
```

When `fleet` is traversed, the variable `v` has reference type `Vehicle`, yet the JVM dispatches `Car.start()` for the first object and `Bike.start()` for the second.
