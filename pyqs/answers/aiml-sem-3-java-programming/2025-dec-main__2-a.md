**Inheritance** is the object-oriented mechanism by which a new class (the **subclass**) acquires the non-private fields and methods of an existing class (the **superclass**) using the `extends` keyword. It models an **IS-A relationship** (for example, a `Car` is a `Vehicle`) so common state and behavior live in one superclass instead of being duplicated across classes, making programs easier to reuse, maintain, and extend.

Java supports three class inheritance mechanisms directly and disallows a fourth to keep member resolution unambiguous:

```mermaid
flowchart TD
    V1["Vehicle"] --> C1["Car (Single)"]
    V2["Vehicle"] --> C2["Car"]
    C2 --> E2["ElectricCar (Multilevel)"]
    V3["Vehicle"] --> C3["Car (Hierarchical)"]
    V3 --> B3["Bike (Hierarchical)"]
```

**1. Single inheritance.** One subclass extends one superclass directly. For example, `Car extends Vehicle` inherits `Vehicle`'s fields and methods and adds car-specific features.

**2. Multilevel inheritance.** A subclass itself acts as the superclass for another class, forming a chain. Extending `ElectricCar` from `Car` (which already extends `Vehicle`) lets `ElectricCar` inherit members from both `Car` and `Vehicle`.

**3. Hierarchical inheritance.** Multiple subclasses inherit from a single shared superclass. Both `Car` and `Bike` extend `Vehicle`, sharing common properties while specializing their own behavior.

**4. Multiple class inheritance (disallowed).** Java forbids `class C extends A, B` to prevent the **diamond problem**, where two parent classes inherit from a common ancestor and define conflicting method bodies or duplicate fields. When a class requires multiple independent contracts, it implements multiple interfaces instead.

```java title="InheritanceDemo.java"
class Vehicle {
    String brand = "Generic";
    void move() {
        System.out.println(brand + " moves");
    }
}

class Car extends Vehicle { // Single inheritance
    int doors = 4;
}

class ElectricCar extends Car { // Multilevel inheritance
    int batteryKwh = 60;
}

class Bike extends Vehicle { // Hierarchical inheritance (with Car)
    boolean hasCarrier = true;
}

public class InheritanceDemo {
    public static void main(String[] args) {
        ElectricCar ev = new ElectricCar();
        ev.brand = "Tata";
        ev.move();
        System.out.println("Doors: " + ev.doors + ", Battery: " + ev.batteryKwh + " kWh");

        Bike bike = new Bike();
        bike.brand = "Honda";
        bike.move();
        System.out.println("Carrier: " + bike.hasCarrier);
    }
}
```

In this program, `Car extends Vehicle` shows single inheritance, `ElectricCar extends Car` extends the chain into multilevel inheritance, and `Bike extends Vehicle` alongside `Car` demonstrates hierarchical inheritance. Choosing the right hierarchy keeps shared code centralized while preserving clean specialization.
