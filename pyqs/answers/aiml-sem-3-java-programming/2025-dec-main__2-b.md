**Abstract class vs. interface.** Both abstract classes and interfaces achieve abstraction and support runtime polymorphism in Java, yet they serve distinct structural roles.

| Feature | Abstract class | Interface |
|---|---|---|
| Multiple inheritance | Single superclass via `extends` | Multiple interfaces via `implements` |
| Fields | Mutable or `final`, any visibility | Implicitly `public static final` constants |
| Constructors | Allowed; invoked through `super()` | Not allowed |
| Methods | Abstract and concrete methods | Abstract, `default`, `static`, and `private` |
| Member visibility | `private`, default, `protected`, `public` | Implicitly `public` (except `private` helpers) |
| Instantiation | Cannot be instantiated directly with `new` | Cannot be instantiated directly with `new` |

Choose an **abstract class** when closely related classes share common state, constructor initialization, or protected helper methods in an *IS-A* hierarchy, and choose an **interface** when unrelated classes share a *CAN-DO* capability or must combine multiple independent contracts.

**Program: Vehicle hierarchy.** The program below defines an abstract class `Vehicle` with a constructor, a concrete method `displayBrand()`, and an abstract method `startEngine()`, which `Car` and `Bike` implement.

```java title="VehicleDemo.java"
abstract class Vehicle {
    String brand;

    Vehicle(String brand) {
        this.brand = brand;
    }

    void displayBrand() {
        System.out.println("Brand: " + brand);
    }

    abstract void startEngine();
}

class Car extends Vehicle {
    Car(String brand) {
        super(brand);
    }

    @Override
    void startEngine() {
        System.out.println(brand + " car engine starts with a key ignition.");
    }
}

class Bike extends Vehicle {
    Bike(String brand) {
        super(brand);
    }

    @Override
    void startEngine() {
        System.out.println(brand + " bike engine starts with a self-starter.");
    }
}

public class VehicleDemo {
    public static void main(String[] args) {
        Vehicle[] fleet = { new Car("Honda"), new Bike("Yamaha") };
        for (Vehicle v : fleet) {
            v.displayBrand();
            v.startEngine();
        }
    }
}
```

**How it works.** An `abstract` class cannot be instantiated directly, so concrete subclasses `Car` and `Bike` extend `Vehicle`, invoke `super(brand)` to initialize the inherited `brand` field, and must provide concrete implementations for the abstract `startEngine()` method. In `main()`, the `Vehicle` array holds both subclass objects, and calling `v.displayBrand()` followed by `v.startEngine()` uses dynamic method dispatch to run `Car.startEngine()` for the `Car` instance (`Honda`) and `Bike.startEngine()` for the `Bike` instance (`Yamaha`).

**Conclusion.** Abstract classes model shared state and partial implementation across related classes, whereas interfaces define flexible behavioral contracts that unrelated classes can implement together.
