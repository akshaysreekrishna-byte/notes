A child class (subclass) implements inheritance in Java using the `extends` keyword in its declaration (`class Child extends Parent`). This establishes an IS-A relationship so the child inherits non-private fields and methods from the parent and can add specialized behavior.

```java
class Vehicle {
    protected String brand = "Generic";

    void start() {
        System.out.println(brand + " vehicle started");
    }
}

public class Car extends Vehicle {
    private int doors = 4;

    void showDetails() {
        System.out.println("Brand: " + brand + ", Doors: " + doors);
    }

    public static void main(String[] args) {
        Car myCar = new Car();
        myCar.start();
        myCar.showDetails();
    }
}
```

In `main()`, `Car` inherits `brand` and `start()` from `Vehicle` via `extends`, then adds its own `doors` field and `showDetails()` method.
