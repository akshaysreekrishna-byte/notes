---
title: "PYQs: Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism"
---

Questions are grouped by marks. Click a question to see its answer.

## Medium answer (4 to 7 marks)

<details>
<summary>

**Q2(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Explain with an example different types of Inheritance mechanisms.

</summary>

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

</details>

<details>
<summary>

**Q2(a)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

How do you prevent a method from being overridden? How do you prevent a class from being inherited?

</summary>

Java uses the `final` modifier to lock down an inheritance hierarchy so subclasses cannot alter critical behavior or class invariants.

**Preventing a method from being overridden.** Declare an instance method with the `final` keyword in the superclass. Subclasses still inherit and invoke a `final` method, but attempting to redefine it in a subclass triggers a compile-time error. Why use it: marking a method `final` guarantees that essential logic, such as a security check or a template step, behaves identically across every subclass. Note that `private` methods are invisible to subclasses and `static` methods undergo method hiding rather than overriding, whereas `final` explicitly forbids overriding an inherited `public` or `protected` method.

**Preventing a class from being inherited.** Place the `final` keyword before the `class` declaration. No class can `extend` a `final` class, and any inheritance attempt fails at compile time. Java marks `java.lang.String` as `final` so no subclass can break its immutability or security guarantees.

**Example.**

```java
class AuthService {
    final void verifyToken() {
        System.out.println("Token verified");
    }
}

class CustomAuth extends AuthService {
    // Compile-time error: cannot override final method verifyToken()
}

final class SecurityConfig {
    String mode = "STRICT";
}

// Compile-time error: cannot inherit from final SecurityConfig

public class FinalDemo {
    public static void main(String[] args) {
        CustomAuth auth = new CustomAuth();
        auth.verifyToken();
        SecurityConfig cfg = new SecurityConfig();
        System.out.println("Mode: " + cfg.mode);
    }
}
```

In `FinalDemo`, `CustomAuth` inherits and invokes `verifyToken()` normally, while both overriding `verifyToken()` and extending `SecurityConfig` are rejected at compile time.

| Target | Syntax | Effect on subclasses |
|---|---|---|
| Method | `final void verifyToken()` | Inherited and callable, but cannot be overridden |
| Class | `final class SecurityConfig` | Cannot be extended with `extends` at all |

</details>

<details>
<summary>

**Q2(b)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

Show how to initialize a one-dimensional array of integers to the value 1 through 5.

</summary>

A one-dimensional integer array in Java is a fixed-length object that stores `int` values at contiguous zero-based indices. You can initialize it directly with a literal initializer or allocate it with `new int[5]` and assign values in a loop.

```java
public class ArrayInitDemo {
    public static void main(String[] args) {
        // Method 1: Array literal initializer
        int[] nums = {1, 2, 3, 4, 5};

        // Method 2: Explicit new with initializer
        int[] copy = new int[] {1, 2, 3, 4, 5};

        // Method 3: Allocate size 5, then fill with a loop
        int[] seq = new int[5];
        for (int i = 0; i < seq.length; i++) {
            seq[i] = i + 1;
        }

        // Traverse and print elements 1 through 5
        for (int value : nums) {
            System.out.print(value + " ");
        }
        System.out.println();
    }
}
```

```text
1 2 3 4 5
```

**Line-by-line explanation.**
- **Array literal (`int[] nums = {1, 2, 3, 4, 5};`):** Allocates a five-element `int` array on the heap and initializes indices `0` through `4` to `1` through `5` in a single statement. Java automatically sets `nums.length` to `5`.
- **Explicit `new` with initializer (`new int[] {1, 2, 3, 4, 5}`):** Creates and populates the same array explicitly, which works both at declaration and when reassigning an existing array variable.
- **Dynamic allocation and loop (`new int[5]`):** Allocates five contiguous `int` slots initialized to the default value `0`. The `for` loop iterates from index `0` up to `seq.length - 1` (`4`) and assigns `i + 1` to each slot.
- **Traversal (`for-each` loop):** Visits each element of `nums` from index `0` to `4` without an index variable and prints `1 2 3 4 5`.

</details>

<details>
<summary>

**Q3(a)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

How Java implements run-time polymorphism?

</summary>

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

</details>

<details>
<summary>

**Q3(b)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

What is the use of inner classes and briefly explain with a code snippet?

</summary>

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

</details>

<details>
<summary>

**Q2(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What are the four principles of Object Oriented Programming. Explain each of them with an example.

</summary>

**Object-Oriented Programming (OOP)** models software as interacting objects that bundle state (fields) and behavior (methods) together. Its four core principles—**encapsulation**, **abstraction**, **inheritance**, and **polymorphism**—isolate internal changes, prevent invalid data writes, promote reuse, and keep large codebases extensible.

**1. Encapsulation.** Encapsulation binds data fields and the methods operating on them inside one class while restricting direct external access. In Java, fields are declared `private` and exposed through `public` methods that validate updates. For example, in `BankAccount`, marking `balance` as `private` prevents external code from setting `balance = -200.0`; all updates pass through `deposit()`, which accepts only positive amounts.

**2. Abstraction.** Abstraction exposes only the essential operations an object provides while hiding internal implementation details. A caller invokes `account.deposit(1500.0)` and `account.getBalance()` without knowing whether the balance is stored in a `double`, derived from a transaction list, or saved in a database. Java supports larger-scale abstraction through `abstract` classes and interfaces.

**3. Inheritance.** Inheritance allows a subclass to acquire non-private fields and methods from a superclass using `extends`, establishing an IS-A relationship for code reuse. For example, `SavingsAccount extends BaseAccount` reuses `deposit()` and `getBalance()` without rewriting balance validation and adds specialized `applyInterest()` logic.

**4. Polymorphism.** Polymorphism means "many forms" and lets a single superclass reference invoke subclass-specific behavior at run time through **dynamic method dispatch**. For instance, an array of `Notification` references holding `EmailNotification` and `SmsNotification` objects runs each subclass's overridden `send()` method when `alert.send(...)` is called.

```java title="OopPrinciplesDemo.java"
class BaseAccount {
    private double balance; // Encapsulation

    public void deposit(double amount) { // Abstraction
        if (amount > 0) balance += amount;
    }

    public double getBalance() { return balance; }
}

class SavingsAccount extends BaseAccount { // Inheritance
    public void applyInterest() { deposit(getBalance() * 0.05); }
}

class Notification {
    public void send(String msg) { System.out.println("Notice: " + msg); }
}

class EmailNotification extends Notification {
    @Override
    public void send(String msg) { System.out.println("Email: " + msg); } // Polymorphism
}

public class OopPrinciplesDemo {
    public static void main(String[] args) {
        SavingsAccount acc = new SavingsAccount();
        acc.deposit(2000.0);
        acc.applyInterest();
        System.out.println("Balance: " + acc.getBalance());

        Notification alert = new EmailNotification();
        alert.send("Balance updated");
    }
}
```

Together, encapsulation protects data, abstraction hides complexity, inheritance eliminates duplication, and polymorphism enables flexible, extensible behavior.

</details>

<details>
<summary>

**Q2(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Write a Java Program to print factorial of n using Method Recursion. The value of number, n is provided within the program itself.

</summary>

**Method recursion** is a technique where a method calls itself on a smaller subproblem until it reaches a terminating **base case**. For a non-negative integer $n$, factorial is defined as $n! = n \times (n - 1)!$ with base cases $0! = 1$ and $1! = 1$.

```java title="FactorialRecursion.java"
public class FactorialRecursion {
    static long factorial(int n) {
        if (n <= 1) {
            return 1; // base case stops recursion
        }
        return n * factorial(n - 1); // recursive step
    }

    public static void main(String[] args) {
        int n = 5; // value provided within the program
        long result = factorial(n);
        System.out.println("Factorial of " + n + " = " + result);
    }
}
```

```text title="Output"
Factorial of 5 = 120
```

**Line-by-line explanation.**
- **`static long factorial(int n)`:** Declares a `static` method so `main()` can call it directly without creating an object, returning `long` to hold larger factorial products without `int` overflow.
- **`if (n <= 1) return 1;`:** Serves as the **base case**. When `n` reaches `1` (or starts at `0` or `1`), the method returns `1` immediately instead of making another call. Without a base case, infinite calls exhaust the call stack and throw `StackOverflowError`.
- **`return n * factorial(n - 1);`:** Performs the **recursive step**, multiplying `n` by the factorial of `n - 1`. Each call pushes a new stack frame storing its own parameter `n` until the base case returns.
- **`main(String[] args)`:** Assigns `int n = 5` inside the program, calls `factorial(n)`, stores the returned value in `result`, and prints `Factorial of 5 = 120`.

**Execution trace for `n = 5`.**
Calling `factorial(5)` pushes five stack frames downward until the base case is hit, then unwinds upward by multiplying each frame's `n` by the returned value:

1. `factorial(5)` waits for `5 * factorial(4)`
2. `factorial(4)` waits for `4 * factorial(3)`
3. `factorial(3)` waits for `3 * factorial(2)`
4. `factorial(2)` waits for `2 * factorial(1)`
5. `factorial(1)` hits `n <= 1` and returns `1`

Unwinding returns $2 \times 1 = 2$, then $3 \times 2 = 6$, then $4 \times 6 = 24$, and finally $5 \times 24 = 120$ to `main()`, which prints the final output.

</details>

## Short answer (1 to 3 marks)

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

List any four benefits of Object-Oriented Development.

</summary>

Object-Oriented Development structures software as interacting classes and objects, providing four key benefits:

- **Modularity:** Each class owns one focused responsibility, simplifying independent development and debugging.
- **Reusability:** Parent classes can be reused across modules without duplicating code.
- **Maintainability:** Hiding fields behind public methods isolates internal changes from callers.
- **Data security:** Access modifiers block direct external writes, enforcing validation through methods.

For example, `SavingsAccount` reuses `BaseAccount` logic while `private` `balance` prevents invalid updates.

</details>

<details>
<summary>

**Q1(f)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Why Static block? When does the static block gets initialized?

</summary>

A **`static` initialization block** (`static { ... }`) initializes `static` class-level variables or executes one-time setup logic (such as setting shared configuration values) that cannot fit in a single declaration line. It runs automatically once in source order when the JVM loads and initializes the class, right after `static` fields receive default values and before `main()` or any constructor executes.

```java
public class StaticBlockDemo {
    static String bankCode;

    static {
        bankCode = "IFSC-101";
        System.out.println("Static block initialized: " + bankCode);
    }

    public static void main(String[] args) {
        System.out.println("Inside main");
    }
}
```

</details>

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

Does a short-circuit operator always evaluate both of its operands?

</summary>

No, a **short-circuit operator** (`&&` or `||`) does not always evaluate both operands. It stops as soon as the left-hand operand alone determines the overall `boolean` result, skipping the right-hand operand to avoid unnecessary work or runtime errors. In `a && b`, if `a` is `false`, `b` is skipped; in `a || b`, if `a` is `true`, `b` is skipped. For example, in `scores != null && scores.length > 0`, a `null` reference never evaluates `scores.length`.

</details>

<details>
<summary>

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

When must an instance variable or method be accessed through an object reference using the dot operator? When can a variable or method be used directly?

</summary>

An instance variable or method must be accessed through an **object reference** and the **dot operator** whenever the code has no implicit current instance—such as from another class or inside a `static` method like `main` (for example, `emp.getName()`). Inside an instance method or constructor of the same class, instance variables and methods can be used directly by name (such as `name` or `computeBonus()`), because Java resolves them on the current `this` object unless shadowed by a local parameter.

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

In class hierarchy, in what order are the constructors executed?

</summary>

In a Java class hierarchy, constructors execute in **superclass-to-subclass order**, starting from `java.lang.Object` down to the instantiated subclass. Because a subclass object contains inherited superclass state, every subclass constructor invokes `super(...)` (explicitly or inserted by the compiler) as its first step, so calls climb up to `Object` and bodies finish top-down. For example, in `Laptop extends Computer extends Device`, `new Laptop()` runs `Device()`, then `Computer()`, and finally `Laptop()`.

</details>

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

How to implement inheritance in a child class. Write down the complete code with an example.

</summary>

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

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Address is a POJO class representing the mailing address containing houseNo, streetName and city as fields. Employee class is also a POJO class which contains fields, name, id, designation and address, where address is the reference object of Address. Write down the Employee and Address classes.

</summary>

```java
class Address {
    private String houseNo;
    private String streetName;
    private String city;

    public Address() {
    }

    public Address(String houseNo, String streetName, String city) {
        this.houseNo = houseNo;
        this.streetName = streetName;
        this.city = city;
    }

    public String getHouseNo() {
        return houseNo;
    }

    public void setHouseNo(String houseNo) {
        this.houseNo = houseNo;
    }

    public String getStreetName() {
        return streetName;
    }

    public void setStreetName(String streetName) {
        this.streetName = streetName;
    }

    public String getCity() {
        return city;
    }

    public void setCity(String city) {
        this.city = city;
    }
}

class Employee {
    private String name;
    private int id;
    private String designation;
    private Address address;

    public Employee() {
    }

    public Employee(String name, int id, String designation, Address address) {
        this.name = name;
        this.id = id;
        this.designation = designation;
        this.address = address;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getDesignation() {
        return designation;
    }

    public void setDesignation(String designation) {
        this.designation = designation;
    }

    public Address getAddress() {
        return address;
    }

    public void setAddress(Address address) {
        this.address = address;
    }
}
```

`Address` and `Employee` are written as **POJO** classes with `private` fields, constructors, and `public` getters and setters. `Employee` models **composition** (a **HAS-A** relationship) by holding an `Address` reference object in its `address` field. Parameterized constructors use `this` to resolve shadowing when assigning fields, while default no-argument constructors allow empty instance creation before updating properties through setters.

</details>

<details>
<summary>

**Q1(f)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What is the ternary operator. Write down a code snippet with an example.

</summary>

The **ternary operator** (`?:`) is Java's conditional operator that takes three operands (`condition ? expr1 : expr2`) to select one of two values inline from a boolean condition. It provides a concise shorthand for a simple `if-else` expression. First, `condition` is evaluated; if it is `true`, `expr1` is evaluated and returned, otherwise `expr2` is evaluated and returned.

```java
public class TernaryDemo {
    public static void main(String[] args) {
        int a = 10, b = 25;
        int max = (a > b) ? a : b;
        System.out.println("Maximum: " + max);
    }
}
```

</details>
