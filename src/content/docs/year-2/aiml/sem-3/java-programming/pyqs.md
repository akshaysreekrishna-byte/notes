---
title: "Question papers: Java Programming"
---

## Dec 2025 / Jan 2026, Main (AI&ML)

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2025 / Jan 2026, Main (AI&ML)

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

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2025 / Jan 2026, Main (AI&ML)

What is the use of the 'throws' keyword?

</summary>

The **`throws`** keyword is used in a method signature to declare checked exceptions that the method does not catch locally and instead propagates up the call stack to its caller. Because the Java compiler (`javac`) requires every checked exception—such as `IOException` or `ClassNotFoundException`—to be either caught or declared, `throws` informs callers that they must handle or re-declare those exceptions.

```java
static int dividePositive(int a, int b) throws IOException {
    if (a == 999) {
        throw new IOException("Simulated I/O log failure");
    }
    return a / b;
}
```

Unlike `throw`, which explicitly raises a single exception object inside a method body, `throws` lists exception types in the method header.

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

What is an Iterator? How is it different from ListIterator?

</summary>

An **`Iterator`** is a cursor in `java.util` that traverses any `Collection` sequentially without exposing its internal structure.

| Feature | `Iterator` | `ListIterator` |
|---|---|---|
| Scope | All `Collection` types | `List` implementations only |
| Direction | Forward only | Forward and backward |
| Modification | `remove()` only | `remove()`, `set()`, `add()` |
| Index access | None | `nextIndex()`, `previousIndex()` |

Use `Iterator` for general forward traversal across sets, queues, or lists, and `ListIterator` when bidirectional traversal, element replacement, or index positions in a `List` are needed.

</details>

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Unit 4: AWT GUI, Event Handling, Applets, and JDBC · Dec 2025 / Jan 2026, Main (AI&ML)

What is the delegation event model?

</summary>

The **Delegation Event Model** is Java's event-handling mechanism in which an **event source** creates an **event object** when its state changes and delegates processing to registered **event listeners** through callback methods.

In plain words, components never poll or pass unhandled events up a container chain. Instead, a listener registers with a source beforehand—such as calling `addActionListener` on a `Button`—so the runtime invokes its `actionPerformed` method directly when a user interacts with that component.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between InputStream and Reader?

</summary>

Both `InputStream` and `Reader` are abstract `java.io` input superclasses differing in the data unit they read.

| Feature | `InputStream` | `Reader` |
|---|---|---|
| Data unit | 8-bit raw byte (`0`–`255`) | 16-bit Unicode char (`0`–`65535`) |
| Target data | Images, audio, binary records | Plain text, CSV, config files |
| Encoding | None; transfers raw bytes | Decodes bytes via character encoding |
| `read()` output | Byte value or `-1` | Character code or `-1` |

Use `InputStream` for binary data that must remain unchanged, and `Reader` for text requiring character encoding.

</details>

<details>
<summary>

**Q1(f)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2025 / Jan 2026, Main (AI&ML)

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

**Q2(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2025 / Jan 2026, Main (AI&ML)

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

**Q2(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between abstract class and interface? Write a program to create an abstract class Vehicle with abstract method startEngine() and implement it in Car and Bike sub classes.

</summary>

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

</details>

<details>
<summary>

**Q3(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

Develop a program using PrintWriter to write employee records with employee_id, employee_name and salary into a text file.

</summary>

The `java.io.PrintWriter` class is a character-oriented output stream that writes formatted text representations of primitive values and strings using `print()`, `println()`, and `printf()`. Wrapping a `FileWriter` inside a `BufferedWriter` and `PrintWriter` buffers character writes in memory before flushing them to disk, making it well suited for writing structured text records such as employee details.

```java
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Scanner;

public class EmployeeRecordWriter {
    public static void main(String[] args) {
        try (Scanner sc = new Scanner(System.in);
             PrintWriter writer = new PrintWriter(
                     new BufferedWriter(new FileWriter("employees.txt")))) {

            System.out.print("Enter number of employees: ");
            int count = sc.nextInt();
            writer.println("employee_id\temployee_name\tsalary");

            for (int i = 1; i <= count; i++) {
                System.out.print("Enter employee_id: ");
                int employeeId = sc.nextInt();
                sc.nextLine(); // consume trailing newline

                System.out.print("Enter employee_name: ");
                String employeeName = sc.nextLine();

                System.out.print("Enter salary: ");
                double salary = sc.nextDouble();

                writer.printf("%d\t%s\t%.2f%n", employeeId, employeeName, salary);
            }

            if (writer.checkError()) {
                System.out.println("An error occurred while writing the file.");
            } else {
                System.out.println("Employee records saved to employees.txt.");
            }
        } catch (IOException e) {
            System.out.println("File error: " + e.getMessage());
        }
    }
}
```

**Stream setup and resource cleanup.** The `try-with-resources` header opens both `Scanner` for keyboard input and `PrintWriter` layered over `BufferedWriter` and `FileWriter("employees.txt")`. Because both classes implement `AutoCloseable`, Java automatically flushes buffered characters and closes the file when the block exits.

**Reading input fields safely.** Inside the `for` loop, `sc.nextInt()` reads `employee_id`. Because `nextInt()` leaves the trailing newline character in the input buffer, a dummy `sc.nextLine()` consumes that newline before the next `sc.nextLine()` reads the full `employee_name` (including spaces). Finally, `sc.nextDouble()` reads `salary`.

**Writing formatted records and checking errors.** `writer.println(...)` writes a tab-separated header row, and `writer.printf("%d\t%s\t%.2f%n", ...)` writes each employee record with `salary` formatted to two decimal places and a platform-independent line break (`%n`). Unlike `FileWriter`, `PrintWriter` methods do not throw `IOException` during writing, so `writer.checkError()` checks the internal error flag while the `catch` block handles file-opening errors.

**Execution trace.** If the user enters `2` followed by `(101, "Asha Rao", 55000.5)` and `(102, "Ravi Kiran", 62000)`, `employees.txt` receives three tab-separated lines:

```text
employee_id	employee_name	salary
101	Asha Rao	55000.50
102	Ravi Kiran	62000.00
```

</details>

<details>
<summary>

**Q3(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2025 / Jan 2026, Main (AI&ML)

Assume an ATM withdrawal scenario, create two threads one that performing withdraw operation continuously and another monitoring low balance on a given account number. Use synchronized block or method on shared balance and throw InsufficientFundsException when balance is less than the withdrawal amount.

</summary>

In a concurrent ATM system, two threads access the same `balance` field: one performs repeated withdrawals while the other monitors for a low balance on a given account number. Without synchronization, interleaving reads and writes causes race conditions and stale memory visibility. Defining a custom checked exception `InsufficientFundsException` (extending `Exception`) signals when a requested withdrawal exceeds the available balance, while `synchronized` methods on the shared `BankAccount` monitor ensure mutual exclusion.

```java
class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String message) {
        super(message);
    }
}

class BankAccount {
    private final String accountNumber;
    private double balance;
    private boolean active = true;

    public BankAccount(String accountNumber, double initialBalance) {
        this.accountNumber = accountNumber;
        this.balance = initialBalance;
    }

    public synchronized void withdraw(double amount) throws InsufficientFundsException {
        if (balance < amount) {
            active = false;
            throw new InsufficientFundsException(
                "Account " + accountNumber + ": insufficient funds (balance="
                + balance + ", requested=" + amount + ")"
            );
        }
        balance -= amount;
        System.out.println("Account " + accountNumber + " withdrew " + amount
            + ", remaining balance: " + balance);
    }

    public synchronized void checkLowBalance(double threshold) {
        if (balance < threshold) {
            System.out.println("ALERT on " + accountNumber
                + ": low balance detected (" + balance + ")");
        }
    }

    public synchronized boolean isActive() {
        return active;
    }
}

public class AtmMonitorDemo {
    public static void main(String[] args) throws InterruptedException {
        BankAccount account = new BankAccount("ACC-1042", 2500.0);

        Thread withdrawThread = new Thread(() -> {
            while (account.isActive()) {
                try {
                    account.withdraw(800.0);
                    Thread.sleep(100);
                } catch (InsufficientFundsException e) {
                    System.out.println("Withdrawal stopped: " + e.getMessage());
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                    break;
                }
            }
        }, "Withdraw-Thread");

        Thread monitorThread = new Thread(() -> {
            while (account.isActive()) {
                account.checkLowBalance(1000.0);
                try {
                    Thread.sleep(80);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                    break;
                }
            }
        }, "Monitor-Thread");

        withdrawThread.start();
        monitorThread.start();
        withdrawThread.join();
        monitorThread.join();
    }
}
```

**Explanation and Trace.**

1. **Custom Exception:** `InsufficientFundsException` subclasses `Exception`, making it a checked exception. Its constructor forwards the diagnostic message to `super(message)`, forcing `withdraw()` to declare `throws InsufficientFundsException` and the withdrawal thread to handle it explicitly.
2. **Intrinsic Monitor Lock:** Marking `withdraw()`, `checkLowBalance()`, and `isActive()` as `synchronized` acquires the `BankAccount` instance monitor (`this`). Because both threads share one `BankAccount` object, mutual exclusion prevents a race condition where `checkLowBalance()` reads a stale or partially updated `balance`, and ensures memory visibility across CPU caches.
3. **Lock Scope and Thread Scheduling:** Calling `Thread.sleep()` outside the `synchronized` methods releases the monitor between iterations so `Withdraw-Thread` and `Monitor-Thread` can alternate without starving each other. Calling `start()` allocates separate call stacks for concurrent execution, whereas calling `run()` directly would execute synchronously on `main`.
4. **Execution Trace:** Starting from `2500.0`, `Withdraw-Thread` deducts `800.0` repeatedly (`1700.0`, `900.0`, `100.0`). Once `balance` falls below `1000.0`, `Monitor-Thread` prints a low-balance alert for `ACC-1042`. On the fourth withdrawal (`100.0 < 800.0`), `withdraw()` sets `active = false` and throws `InsufficientFundsException`. The `catch` block prints the error, `isActive()` returns `false`, and both threads finish cleanly before `main` returns past `join()`.

</details>

<details>
<summary>

**Q4(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

What is a BitSet? Explain with an appropriate example where using BitSet is more efficient than using a boolean array.

</summary>

**What BitSet is.** A `java.util.BitSet` is a growable vector of bit flags indexed by non-negative integers (`0, 1, 2, ...`). Every bit represents a boolean state (`true` when set to `1`, `false` when cleared to `0`), and all bits start as `false` by default. Unlike fixed-size arrays, a `BitSet` expands automatically whenever a higher index is set.

**Why BitSet is more efficient than a boolean array.** In the JVM, a `boolean[]` typically uses one full byte (8 bits) per element so each flag is directly addressable in memory. In contrast, `BitSet` packs 64 flags into each internal 64-bit `long` word (`long[]`). For dense flag sets, `BitSet` therefore uses roughly one-eighth the memory of a `boolean[]`: storing 64,000 flags needs about 64,000 bytes in a `boolean[]`, compared with only 1,000 `long` words (8,000 bytes) in a `BitSet`. In addition, bitwise operations such as intersection (`and`), union (`or`), and symmetric difference (`xor`) process 64 flags per CPU word operation instead of iterating one element at a time.

**How BitSet works.** Programs create a `BitSet` with `new BitSet()` or `new BitSet(int nbits)` and manipulate bits through `set(int index)`, `clear(int index)`, and `get(int index)`. Bulk set methods such as `and(BitSet other)`, `or(BitSet other)`, and `xor(BitSet other)` mutate the target `BitSet` in place.

**Example: tracking lab attendance across 10,000 students.** Suppose a college records which students out of 10,000 attended Lab A and Lab B, and wants to find students who attended both labs.

```java
import java.util.BitSet;

public class AttendanceBitSetDemo {
    public static void main(String[] args) {
        BitSet labA = new BitSet(10000);
        BitSet labB = new BitSet(10000);

        labA.set(101); labA.set(205); labA.set(9999);
        labB.set(205); labB.set(450); labB.set(9999);

        BitSet bothLabs = (BitSet) labA.clone();
        bothLabs.and(labB); // intersects 64 flags per CPU word

        System.out.println("Attended both: " + bothLabs);
        System.out.println("Student 205 attended both? " + bothLabs.get(205));
    }
}
```

With two `boolean[10000]` arrays, storing the flags requires about 20,000 bytes and finding `bothLabs` requires a 10,000-step `for` loop. With `BitSet`, each set occupies only about 1,256 bytes (157 `long` words) and `bothLabs.and(labB)` computes the entire intersection in 157 word-level bitwise AND operations.

**Conclusion.** `BitSet` outperforms `boolean[]` whenever a program stores thousands of dense boolean flags or performs frequent bulk set intersections and unions.

</details>

<details>
<summary>

**Q4(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

Differentiate between StringTokenizer and split() method. When would you prefer one over the other? Write a program to read a sentence from the user and split it in to words.

</summary>

**Comparison.** Both `StringTokenizer` and `String.split()` break text into substrings, but they differ in delimiter matching, return type, and handling of empty fields.

| Feature | `StringTokenizer` | `String.split()` |
|---|---|---|
| Package and kind | Legacy class in `java.util` | Instance method in `java.lang.String` |
| Delimiter rule | Set of independent single characters | Regular expression pattern |
| Empty tokens | Skips consecutive delimiters | Preserves empty strings `""` between delimiters |
| Return style | Sequential cursor (`hasMoreTokens()`, `nextToken()`) | Allocates and returns a `String[]` array |
| Returning delimiters | Optional via `returnDelims` flag | Discards matched delimiters |
| Recommended usage | Maintained for legacy compatibility | Preferred in modern Java applications |

**When to prefer one over the other.** Prefer `String.split()` in new code whenever you need regular-expression delimiters such as `"\\s+"` for multiple spaces, indexed random access through a `String[]` array, or preservation of empty fields between consecutive separators. Prefer `StringTokenizer` when maintaining older Java code, tokenizing strictly on fixed single-character delimiters without regex compilation overhead, or when delimiters themselves must be returned as tokens.

**Program to read and split a sentence.**

```java
import java.util.Scanner;

public class SentenceSplitter {
    public static void main(String[] args) {
        try (Scanner sc = new Scanner(System.in)) {
            System.out.print("Enter a sentence: ");
            String sentence = sc.nextLine().trim();

            if (sentence.isEmpty()) {
                System.out.println("No words entered.");
                return;
            }

            String[] words = sentence.split("\\s+");
            System.out.println("Words in the sentence:");
            for (String word : words) {
                System.out.println(word);
            }
        }
    }
}
```

**How the program works.** The `try`-with-resources block creates a `Scanner` attached to `System.in` and closes it automatically when finished. Calling `sc.nextLine()` reads the entire input line, and `trim()` removes leading or trailing spaces. The `isEmpty()` guard exits cleanly if the user submits a blank line. Otherwise, `split("\\s+")` splits on one or more whitespace characters so multiple spaces never create empty elements, and the enhanced `for` loop prints each word.

</details>

<details>
<summary>

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 4: AWT GUI, Event Handling, Applets, and JDBC · Dec 2025 / Jan 2026, Main (AI&ML)

Explain event delegation model with an example.

</summary>

The **Delegation Event Model**, introduced in Java 1.1, is the standard event-handling mechanism in AWT and Swing. Earlier Java 1.0 dispatched events up a hierarchy of parent containers, forcing components to inspect and forward events they did not use. The delegation model replaces that chain by allowing an event source to notify only the objects that explicitly register to receive its events. This decouples user-interface presentation from application logic and prevents wasted CPU cycles on unhandled interactions.

**Core Participants**

Every interaction in `java.awt.event` involves three collaborating components:

- **Event Source:** An object, such as a `Button`, `TextField`, or `Frame`, whose state change triggers an event. It exposes `addTypeListener()` and `removeTypeListener()` methods for listener management.
- **Event Object:** An instance descending from `java.util.EventObject` through `java.awt.AWTEvent`—such as `ActionEvent`, `MouseEvent`, or `KeyEvent`—that encapsulates details including the source reference, timestamp, or coordinates.
- **Event Listener:** An object implementing a listener interface (extending `java.util.EventListener`, such as `ActionListener` or `MouseListener`) whose callback method executes upon notification.

```mermaid
flowchart LR
    U["User Action"] --> S["Event Source"]
    S -->|"creates"| E["Event Object"]
    S -->|"notifies"| L["Registered Listener"]
    L -->|"runs"| C["Callback Method"]
```

**How Delegation Works**

1. **Registration:** The program attaches a listener to a source via `addTypeListener(listener)`. Multiple listeners may subscribe to the same source.
2. **Event Generation:** A user gesture, such as clicking a button or pressing a key, alters the source's state.
3. **Dispatch:** The runtime builds an event object and invokes the matching callback on every registered listener.
4. **Cleanup:** Unneeded listeners are detached with `removeTypeListener(listener)`.

**Example**

```java
import java.awt.*;
import java.awt.event.*;

public class ButtonEventDemo extends Frame implements ActionListener {
    private final Label status = new Label("Waiting for click");

    public ButtonEventDemo() {
        setLayout(new FlowLayout());
        Button clickBtn = new Button("Click Me");
        clickBtn.addActionListener(this);

        add(clickBtn);
        add(status);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });

        setSize(280, 140);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        status.setText("Button clicked: " + e.getActionCommand());
    }

    public static void main(String[] args) {
        new ButtonEventDemo();
    }
}
```

In this example, `clickBtn` is the event source, `ActionEvent` is the event object, and the `ButtonEventDemo` instance is the registered `ActionListener` whose `actionPerformed()` callback updates the label. For multi-method interfaces like `WindowListener`, adapter classes such as `WindowAdapter` avoid writing empty stub methods. Overall, the Delegation Event Model keeps GUI code modular, responsive, and easy to maintain.

</details>

<details>
<summary>

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 4: AWT GUI, Event Handling, Applets, and JDBC · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to create a menu bar with File -> New, Open, Exit and show message on selecting each item.

</summary>

The following Swing program builds a `JFrame` containing a `JMenuBar` with a `File` menu (`New`, `Open`, and `Exit` items). Selecting any item displays a corresponding message using `JOptionPane.showMessageDialog` and updates a status label.

```java
import java.awt.BorderLayout;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JMenu;
import javax.swing.JMenuBar;
import javax.swing.JMenuItem;
import javax.swing.JOptionPane;
import javax.swing.SwingConstants;
import javax.swing.SwingUtilities;

public class FileMenuDemo extends JFrame implements ActionListener {
    private final JMenuItem newItem;
    private final JMenuItem openItem;
    private final JMenuItem exitItem;
    private final JLabel statusLabel;

    public FileMenuDemo() {
        super("Menu Bar Demo");
        setLayout(new BorderLayout());

        JMenuBar menuBar = new JMenuBar();
        JMenu fileMenu = new JMenu("File");

        newItem = new JMenuItem("New");
        openItem = new JMenuItem("Open");
        exitItem = new JMenuItem("Exit");

        newItem.addActionListener(this);
        openItem.addActionListener(this);
        exitItem.addActionListener(this);

        fileMenu.add(newItem);
        fileMenu.add(openItem);
        fileMenu.addSeparator();
        fileMenu.add(exitItem);
        menuBar.add(fileMenu);
        setJMenuBar(menuBar);

        statusLabel = new JLabel("Select an item from the File menu", SwingConstants.CENTER);
        add(statusLabel, BorderLayout.CENTER);

        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(360, 220);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        Object source = e.getSource();
        if (source == newItem) {
            statusLabel.setText("New selected");
            JOptionPane.showMessageDialog(this, "New file created.");
        } else if (source == openItem) {
            statusLabel.setText("Open selected");
            JOptionPane.showMessageDialog(this, "Open file selected.");
        } else if (source == exitItem) {
            statusLabel.setText("Exiting application");
            JOptionPane.showMessageDialog(this, "Exiting application.");
            dispose();
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(FileMenuDemo::new);
    }
}
```

**How the Program Works**

1. **Thread-safe startup:** `main()` calls `SwingUtilities.invokeLater(FileMenuDemo::new)` so every Swing widget is constructed on the Event Dispatch Thread, preventing thread-safety glitches during user-interface initialization.
2. **Frame and menu hierarchy:** Inside the constructor, `JFrame` sets a `BorderLayout` and configures `EXIT_ON_CLOSE` so closing the window terminates the JVM. A `JMenuBar` is created and attached to the frame using `setJMenuBar(menuBar)` rather than `add()`, placing it in the dedicated header area above the content pane. A `JMenu` labeled `"File"` holds three `JMenuItem` objects (`newItem`, `openItem`, `exitItem`), with `fileMenu.addSeparator()` inserting a visual divider before `Exit`.
3. **Listener registration:** Following the Delegation Event Model, each `JMenuItem` acts as an event source. Calling `addActionListener(this)` registers the `FileMenuDemo` instance as the `ActionListener` for all three items, while `statusLabel` is centered inside the frame to reflect the latest selection.
4. **Event handling trace:** Clicking any menu item fires an `ActionEvent` and invokes `actionPerformed(ActionEvent e)`. Comparing `e.getSource()` against each `JMenuItem` reference identifies the selected item:
   - Selecting **New** updates `statusLabel` to `"New selected"` and displays a modal message box `"New file created."` via `JOptionPane.showMessageDialog`.
   - Selecting **Open** updates `statusLabel` to `"Open selected"` and displays `"Open file selected."`.
   - Selecting **Exit** displays `"Exiting application."` and calls `dispose()` to release window resources and end the program.

</details>

<details>
<summary>

**Q6(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between BufferedReader and FileReader? Write a program that uses BufferedReader to count the number of lines in a file.

</summary>

Both `FileReader` and `BufferedReader` belong to `java.io` and inherit from `Reader` to handle 16-bit Unicode text, but they serve distinct roles in an input pipeline.

**Difference between `BufferedReader` and `FileReader`.**

| Feature | `FileReader` | `BufferedReader` |
|---|---|---|
| Role | Source stream that connects directly to a text file | Wrapper stream that adds buffering to any `Reader` |
| Buffer support | No internal character buffer; decodes on small reads | Uses an internal 8192-character buffer by default |
| Line reading | Reads a single `int` character or `char[]` array | Provides `readLine()` to return a whole `String` |
| Performance | Frequent underlying decoding calls for small reads | Refills the buffer in bulk, reducing I/O overhead |
| Chaining | Wraps a file path or `File` object directly | Wraps another `Reader` such as `FileReader` |

Use `FileReader` directly only when reading raw characters into a large custom array, and wrap it inside `BufferedReader` whenever reading line-oriented text or iterating through large files.

**Program to count lines using `BufferedReader`.**

```java
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class LineCounter {
    public static void main(String[] args) {
        int lineCount = 0;

        try (BufferedReader reader = new BufferedReader(new FileReader("notes.txt"))) {
            while (reader.readLine() != null) {
                lineCount++;
            }
            System.out.println("Total number of lines: " + lineCount);
        } catch (IOException e) {
            System.out.println("Error reading file: " + e.getMessage());
        }
    }
}
```

**Explanation.** First, `new FileReader("notes.txt")` opens the character stream from disk, and `BufferedReader` wraps it to buffer incoming characters in memory. Declaring `reader` inside a `try-with-resources` block ensures Java invokes `close()` automatically even if an `IOException` occurs. Inside the `while` loop, `reader.readLine()` reads one line of text per iteration without trailing newline characters and returns `null` when the end of the file is reached. Each non-null line increments `lineCount`. After the loop exits, the program prints the total line count.

</details>

<details>
<summary>

**Q6(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to implement custom serialization by overriding writeObject() and readObject() methods.

</summary>

**Concept.** Default serialization saves every non-`transient`, non-`static` field directly, while `transient` fields are skipped and restored as `null` or `0`. When sensitive fields like passwords or PINs must be masked before storage and restored on load, a `Serializable` class implements custom serialization by defining two `private` callback methods: `writeObject(ObjectOutputStream out)` and `readObject(ObjectInputStream in)`. Although often described as overriding, these methods are `private` callbacks detected and invoked via reflection by the serialization streams rather than public methods from `Serializable`.

**Program for custom serialization using `writeObject()` and `readObject()`.**

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;

class UserAccount implements Serializable {
    private static final long serialVersionUID = 1L;
    private String username;
    private transient String password;

    public UserAccount(String username, String password) {
        this.username = username;
        this.password = password;
    }

    private void writeObject(ObjectOutputStream out) throws IOException {
        out.defaultWriteObject();
        String masked = "ENC:" + new StringBuilder(password).reverse();
        out.writeUTF(masked);
    }

    private void readObject(ObjectInputStream in) throws IOException, ClassNotFoundException {
        in.defaultReadObject();
        String stored = in.readUTF();
        String payload = stored.replaceFirst("^ENC:", "");
        this.password = new StringBuilder(payload).reverse().toString();
    }

    @Override
    public String toString() {
        return "UserAccount{username='" + username + "', password='" + password + "'}";
    }
}

public class CustomSerializationDemo {
    public static void main(String[] args) {
        UserAccount account = new UserAccount("ananya", "java2026");

        try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("account.ser"))) {
            out.writeObject(account);
            System.out.println("Serialized successfully.");
        } catch (IOException e) {
            e.printStackTrace();
        }

        try (ObjectInputStream in = new ObjectInputStream(new FileInputStream("account.ser"))) {
            UserAccount restored = (UserAccount) in.readObject();
            System.out.println("Restored: " + restored);
        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

**Trace and explanation.** In `UserAccount`, `password` is marked `transient` so Java's default reflection-based mechanism skips it and does not write the plain-text password to disk. When `out.writeObject(account)` runs in `main()`, `ObjectOutputStream` detects the `private` `writeObject()` method via reflection and invokes it automatically. Calling `out.defaultWriteObject()` first serializes all non-`transient` fields such as `username` using the standard stream protocol. Next, `writeObject()` reverses the password, prepends `"ENC:"`, and appends the masked string to the stream with `out.writeUTF()`.

During deserialization, `in.readObject()` skips `UserAccount`'s constructor, allocates memory, and invokes the `private` `readObject()` callback. Calling `in.defaultReadObject()` first populates `username` from the stream. Then `in.readUTF()` reads the custom string in the exact order it was written, strips the `"ENC:"` prefix, and reverses the characters back to `"java2026"`. Matching the write and read sequence strictly prevents stream corruption or `EOFException`. Thus, custom serialization protects sensitive `transient` fields or validates object invariants while keeping the automatic handling of regular `Serializable` fields intact.

</details>

<details>
<summary>

**Q7(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 4: AWT GUI, Event Handling, Applets, and JDBC · Dec 2025 / Jan 2026, Main (AI&ML)

Create a GUI calculator using GridLayout that performs basic arithmetic operations on numbers 0-5 such as add, multiply and divide. Use event listeners for button clicks and display the result in a text field.

</summary>

The calculator extends AWT `Frame` to create a top-level window, displays input and results in a `TextField`, arranges the keypad with `GridLayout`, and processes button clicks through `ActionListener`.

```java
import java.awt.BorderLayout;
import java.awt.Button;
import java.awt.Frame;
import java.awt.GridLayout;
import java.awt.Panel;
import java.awt.TextField;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;

public class CalculatorApp extends Frame implements ActionListener {
    private final TextField display = new TextField("0");
    private double firstOperand = 0;
    private String pendingOperator = "";
    private boolean startNewInput = true;

    public CalculatorApp() {
        super("GridLayout Calculator");
        setLayout(new BorderLayout(6, 6));

        display.setEditable(false);
        add(display, BorderLayout.NORTH);

        Panel buttonPanel = new Panel(new GridLayout(4, 3, 5, 5));
        String[] labels = {
            "0", "1", "2",
            "3", "4", "5",
            "+", "-", "*",
            "/", "=", "C"
        };

        for (String label : labels) {
            Button btn = new Button(label);
            btn.addActionListener(this);
            buttonPanel.add(btn);
        }
        add(buttonPanel, BorderLayout.CENTER);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });

        setSize(280, 320);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        String cmd = e.getActionCommand();

        if (display.getText().startsWith("Error") && !cmd.equals("C")) {
            display.setText("0");
            firstOperand = 0;
            pendingOperator = "";
            startNewInput = true;
        }

        if (cmd.charAt(0) >= '0' && cmd.charAt(0) <= '5') {
            if (startNewInput || display.getText().equals("0")) {
                display.setText(cmd);
                startNewInput = false;
            } else {
                display.setText(display.getText() + cmd);
            }
        } else if (cmd.equals("C")) {
            display.setText("0");
            firstOperand = 0;
            pendingOperator = "";
            startNewInput = true;
        } else if (cmd.equals("=")) {
            if (!pendingOperator.isEmpty()) {
                double secondOperand = Double.parseDouble(display.getText());
                calculateResult(secondOperand);
                pendingOperator = "";
                startNewInput = true;
            }
        } else {
            firstOperand = Double.parseDouble(display.getText());
            pendingOperator = cmd;
            startNewInput = true;
        }
    }

    private void calculateResult(double secondOperand) {
        double result;
        switch (pendingOperator) {
            case "+":
                result = firstOperand + secondOperand;
                break;
            case "-":
                result = firstOperand - secondOperand;
                break;
            case "*":
                result = firstOperand * secondOperand;
                break;
            case "/":
                if (secondOperand == 0) {
                    display.setText("Error: Divide by 0");
                    return;
                }
                result = firstOperand / secondOperand;
                break;
            default:
                return;
        }
        display.setText(String.valueOf(result));
    }

    public static void main(String[] args) {
        new CalculatorApp();
    }
}
```

**Frame and display setup.** The constructor sets `BorderLayout` on the `Frame` and places a non-editable `TextField` in `BorderLayout.NORTH` so users cannot type invalid characters directly. A `WindowAdapter` anonymous inner class overrides `windowClosing` to call `dispose()` when the close button is clicked.

**GridLayout keypad.** A `Panel` configured with `new GridLayout(4, 3, 5, 5)` sits in `BorderLayout.CENTER`. It arranges twelve equally sized cells—digits `0` through `5`, the four operators (`+`, `-`, `*`, `/`), equals (`=`), and clear (`C`)—with five-pixel horizontal and vertical gaps.

**Event listener registration.** Every `Button` registers `this` via `addActionListener(this)` under the Delegation Event Model. When clicked, the button fires an `ActionEvent` carrying its label to `actionPerformed(ActionEvent e)`.

**Execution trace.** Suppose the user clicks `4`, `*`, `5`, and `=`. Clicking `4` writes `"4"` into `display` and clears `startNewInput`. Clicking `*` parses `firstOperand` as `4.0`, stores `"*"` in `pendingOperator`, and sets `startNewInput` to `true`. Clicking `5` replaces the text with `"5"`. Clicking `=` reads `secondOperand` as `5.0`, calls `calculateResult`, multiplies the two values, and updates `display` to `"20.0"`. Dividing by `0` shows `"Error: Divide by 0"` instead of throwing an exception or displaying `Infinity`.

**Conclusion.** Nesting a `GridLayout` panel inside a `BorderLayout` frame keeps the output field full-width while scaling all twelve calculator buttons uniformly when the window resizes.

</details>

<details>
<summary>

**Q7(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program that attempts to convert a string array of mixed values into integers. Use exception handling to skip non-numeric values and continue processing.

</summary>

Converting a mixed `String` array into integers requires parsing each element with `Integer.parseInt()`. Because `Integer.parseInt()` throws the unchecked `NumberFormatException` whenever an element is non-numeric or `null`, placing the `try-catch` block **inside** the loop ensures that a single invalid string is caught and skipped without terminating the rest of the iteration.

```java
import java.util.Arrays;

public class StringArrayToInt {
    public static void main(String[] args) {
        String[] inputs = {"42", "hello", "15", "3.14", "-8", "", "100", null};
        int[] validNumbers = new int[inputs.length];
        int validCount = 0;
        int skippedCount = 0;

        for (String item : inputs) {
            try {
                int parsed = Integer.parseInt(item);
                validNumbers[validCount] = parsed;
                validCount++;
                System.out.println("Converted \"" + item + "\" -> " + parsed);
            } catch (NumberFormatException e) {
                skippedCount++;
                System.out.println("Skipped non-numeric value: \"" + item + "\"");
            }
        }

        int[] result = Arrays.copyOf(validNumbers, validCount);
        System.out.println("Valid integers: " + Arrays.toString(result));
        System.out.println("Total converted: " + validCount + ", skipped: " + skippedCount);
    }
}
```

**Sample Output.**

```text
Converted "42" -> 42
Skipped non-numeric value: "hello"
Converted "15" -> 15
Skipped non-numeric value: "3.14"
Converted "-8" -> -8
Skipped non-numeric value: ""
Converted "100" -> 100
Skipped non-numeric value: "null"
Valid integers: [42, 15, -8, 100]
Total converted: 4, skipped: 4
```

**Line-by-Line Explanation and Trace.**

1. **Mixed Array Initialization:** The `inputs` array combines valid integer strings (`"42"`, `"15"`, `"-8"`, `"100"`) with non-numeric values (`"hello"`, `"3.14"`, `""`, `null`) to test every failure case. Because `validNumbers` is allocated with length `inputs.length`, it can hold at most all elements if every string is valid.
2. **Placing `try` Inside the Loop:** Inside the enhanced `for` loop, `Integer.parseInt(item)` attempts decimal integer conversion. Placing `try-catch` inside the loop body isolates each element: if the `try` block wrapped the entire loop instead, the first invalid string (`"hello"`) would abort iteration immediately and skip `"15"`, `"-8"`, and `"100"`.
3. **Catching `NumberFormatException`:** `NumberFormatException` is an unchecked subclass of `IllegalArgumentException` and `RuntimeException`, so Java does not require a `throws` clause. Whenever `Integer.parseInt()` receives alphabetic text (`"hello"`), floating-point notation (`"3.14"`), an empty string (`""`), or `null`, it throws `NumberFormatException`. Control jumps to the `catch` block, which prints the skipped value, increments `skippedCount`, and lets the loop advance to the next element.
4. **Compacting the Output Array:** Valid integers are stored sequentially at `validNumbers[validCount++]`, while invalid entries leave `validCount` unchanged. After the loop finishes, `Arrays.copyOf(validNumbers, validCount)` slices out unused trailing zeros, returning `[42, 15, -8, 100]` with four converted and four skipped items.

</details>

## Nov 2025, Class Test-II (CSE)

### Part A

<details>
<summary>

**Q1** · <span class="pyq-badge short">2 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

Write a short notes on Map.Entry interface and what are the methods that give you access to a map entry.

</summary>

**`Map.Entry`** is a nested interface in `java.util.Map` representing a single key-value pair. Calling `entrySet()` on a map returns a set of `Map.Entry` objects for direct traversal without repeated `get()` lookups.

Its three core access methods are:
- **`getKey()`:** returns the entry's key.
- **`getValue()`:** returns the entry's value.
- **`setValue(V value)`:** updates the value in place.

For example, looping over `marks.entrySet()` lets you read `entry.getKey()` and update a score via `entry.setValue(90)`.

</details>

<details>
<summary>

**Q2** · <span class="pyq-badge short">2 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

Mention the reason why type wrappers are needed.

</summary>

Java primitive types store raw values rather than objects, whereas object-oriented APIs such as the Collection Framework (`ArrayList`, `HashMap`) and generics work exclusively with objects. **Type wrapper classes** in `java.lang` (such as `Integer`, `Double`, and `Character`) enclose a primitive value inside an immutable `Object` so it can be stored in collections, represent `null`, and use utility conversion methods like `Integer.parseInt("42")`. For example, `ArrayList<Integer>` stores `int` values via autoboxing, which a primitive `int` cannot do directly.

</details>

<details>
<summary>

**Q3** · <span class="pyq-badge short">2 marks</span> · Unit 4: AWT GUI, Event Handling, Applets, and JDBC · Nov 2025, Class Test-II (CSE)

What do adapter classes do?

</summary>

An **adapter class** in `java.awt.event` is an abstract helper class that implements a multi-method event listener interface using empty method bodies.

Adapter classes exist so programmers do not have to write empty stub definitions for unused interface methods. You extend the adapter—typically as an anonymous inner class—and override only the callback methods your application needs. For example, extending `WindowAdapter` lets you override only `windowClosing` instead of implementing all seven methods declared in `WindowListener`.

</details>

<details>
<summary>

**Q4** · <span class="pyq-badge short">2 marks</span> · Unit 5: Swing Components and Java Servlets · Nov 2025, Class Test-II (CSE)

What is the difference between a checkbox and a radio button?

</summary>

| Feature | Checkbox (`JCheckBox`) | Radio Button (`JRadioButton`) |
|---|---|---|
| Selection | Zero, one, or many options | One option per `ButtonGroup` |
| Shape | Square box with check mark | Circular button with inner dot |
| Deselection | Clicking again unchecks it | Clicking another option deselects it |
| Use case | Independent feature toggles | Mutually exclusive choices |

Use `JCheckBox` when users can pick multiple independent options, and `JRadioButton` inside a `ButtonGroup` when only one choice is allowed.

</details>

<details>
<summary>

**Q5** · <span class="pyq-badge short">2 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

File defines many methods that obtain the standard properties of a File object, list the various File properties.

</summary>

A `java.io.File` object represents an abstract pathname on disk and exposes methods to inspect its standard properties without opening a stream. Key properties include existence (`exists()`), file or directory name (`getName()`), full filesystem path (`getAbsolutePath()`), byte size (`length()`), read and write permissions (`canRead()`, `canWrite()`), entry type (`isFile()`, `isDirectory()`), and directory entries (`listFiles()`). For example, `folder.isDirectory()` and `folder.length()` check whether a path is a folder and report its byte size.

</details>

### Part B

<details>
<summary>

**Q6(a)** · <span class="pyq-badge medium">5 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

Write a program that demonstrates Data Output Stream and Data Input Stream which writes and then reads back various types of data to and from a file.

</summary>

`DataOutputStream` and `DataInputStream` in `java.io` are byte-stream wrappers that write and read Java primitive types and UTF strings in platform-independent big-endian binary format. Unlike text writers such as `PrintWriter`, they store raw binary representations so numeric values keep their exact precision without text conversion.

```java
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;

public class DataStreamDemo {
    public static void main(String[] args) {
        String fileName = "student.dat";

        // Writing various data types to the binary file
        try (DataOutputStream out = new DataOutputStream(
                new BufferedOutputStream(new FileOutputStream(fileName)))) {
            out.writeInt(101);
            out.writeDouble(8.75);
            out.writeBoolean(true);
            out.writeChar('A');
            out.writeUTF("Asha");
        } catch (IOException e) {
            System.out.println("Write error: " + e.getMessage());
        }

        // Reading back in the exact same type order
        try (DataInputStream in = new DataInputStream(
                new BufferedInputStream(new FileInputStream(fileName)))) {
            int roll = in.readInt();
            double gpa = in.readDouble();
            boolean passed = in.readBoolean();
            char grade = in.readChar();
            String name = in.readUTF();

            System.out.println("Roll: " + roll + ", Name: " + name);
            System.out.println("GPA: " + gpa + ", Grade: " + grade + ", Passed: " + passed);
        } catch (IOException e) {
            System.out.println("Read error: " + e.getMessage());
        }
    }
}
```

```text
Roll: 101, Name: Asha
GPA: 8.75, Grade: A, Passed: true
```

**How the program works.**

1. **Stream layering:** `FileOutputStream` and `FileInputStream` connect directly to `student.dat` on disk. Wrapping them with `BufferedOutputStream` and `BufferedInputStream` adds an 8 KB in-memory buffer that reduces operating-system calls, while `DataOutputStream` and `DataInputStream` provide typed primitive and string methods on top.
2. **Writing binary data:** Inside the first `try` block, `writeInt()`, `writeDouble()`, `writeBoolean()`, `writeChar()`, and `writeUTF()` encode each argument into big-endian bytes (for instance, 4 bytes for `int`, 8 bytes for `double`, and length-prefixed UTF-8 for `String`).
3. **Matching read sequence:** Because a binary file stores raw bytes with no field names or type tags, `DataInputStream` must call `readInt()`, `readDouble()`, `readBoolean()`, `readChar()`, and `readUTF()` in the exact same order to reconstruct each value accurately. Reading a file written by `DataOutputStream` with a character stream like `BufferedReader` produces garbled output.
4. **Automatic closing:** Both wrapper streams implement `Closeable` (which extends `AutoCloseable`), so `try-with-resources` closes the output stream before reading begins and releases all file descriptors cleanly even if an `IOException` occurs.

</details>

<details>
<summary>

**Q6(b)** · <span class="pyq-badge medium">5 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

Explain about comparator and comparable and also mention the snippet to sort accounts by last name using comparator.

</summary>

Objects in a Java collection cannot be sorted with `Collections.sort()` or `list.sort()` unless Java knows how to compare two instances. The framework provides two interfaces for ordering: `Comparable` for natural order and `Comparator` for custom order.

**1. `Comparable<T>` (Natural Ordering).** Located in `java.lang`, `Comparable` is implemented by the class itself, which overrides `compareTo(T other)`. It returns a negative integer, zero, or a positive integer when `this` is less than, equal to, or greater than `other`. It defines one default sort order for the class.

**2. `Comparator<T>` (Custom Ordering).** Located in `java.util`, `Comparator` is implemented externally (as a separate class, anonymous class, or lambda) by overriding `compare(T a, T b)`. It supports multiple sort orders without modifying the target class and is preferred when sorting by different attributes such as last name or balance.

| Feature | `Comparable<T>` | `Comparator<T>` |
|---|---|---|
| Package | `java.lang` | `java.util` |
| Method | `compareTo(T other)` | `compare(T a, T b)` |
| Sort sequences | Single natural order | Multiple custom orders |
| Target class change | Class must implement it | Target class stays unchanged |

**Snippet to sort `Account` objects by last name using `Comparator`.**

```java
import java.util.*;

class Account {
    int accountNo;
    String firstName;
    String lastName;

    Account(int accountNo, String firstName, String lastName) {
        this.accountNo = accountNo;
        this.firstName = firstName;
        this.lastName = lastName;
    }

    @Override
    public String toString() {
        return accountNo + ": " + firstName + " " + lastName;
    }
}

public class AccountSortDemo {
    public static void main(String[] args) {
        List<Account> accounts = new ArrayList<>(List.of(
            new Account(102, "Asha", "Verma"),
            new Account(101, "Kiran", "Rao"),
            new Account(103, "Meera", "Nair")
        ));

        Comparator<Account> byLastName = new Comparator<Account>() {
            @Override
            public int compare(Account a, Account b) {
                return a.lastName.compareToIgnoreCase(b.lastName);
            }
        };

        Collections.sort(accounts, byLastName);
        System.out.println(accounts);
    }
}
```

In this snippet, `byLastName` overrides `compare(Account a, Account b)` using `String.compareToIgnoreCase()`, sorting the list alphabetically by `lastName`.

</details>

<details>
<summary>

**Q7(a)** · <span class="pyq-badge medium">5 marks</span> · Unit 5: Swing Components and Java Servlets · Nov 2025, Class Test-II (CSE)

What is MVC architecture? How does Java swing make use of it?

</summary>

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

</details>

<details>
<summary>

**Q7(b)** · <span class="pyq-badge medium">5 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

Explain about serialization and externalization and mention the methods used in both

</summary>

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

</details>

<details>
<summary>

**Q8(a)** · <span class="pyq-badge medium">5 marks</span> · Unit 5: Swing Components and Java Servlets · Nov 2025, Class Test-II (CSE)

What type of event handling mechanism is used by Swing, explain in detail.

</summary>

Java Swing uses the **Delegation Event Model** (defined in `java.awt.event` and extended for Swing controls in `javax.swing.event`) to process user interactions.

**What the Delegation Event Model is.** In this model, an **event source** (such as a `JButton`, `JTextField`, or `JCheckBox`) detects a state change, creates an **event object** describing what happened, and dispatches it directly to every registered **event listener** by calling its callback method.

**Why Swing uses it.** Early Java 1.0 propagated events upward through a chain of parent containers, forcing components to inspect and forward events they did not need. Direct delegation removes that polling overhead, sends events only to interested listeners, and cleanly separates GUI layout from application logic.

```mermaid
flowchart LR
    U["User Action"] --> S["Swing Event Source"]
    S -->|"creates"| E["Event Object"]
    S -->|"notifies"| L["Registered Listener"]
    L -->|"executes"| C["Callback Method"]
```

**How event handling works in four steps.**
1. **Listener registration:** A handler subscribes to a source using `addTypeListener(listener)`, such as `submitBtn.addActionListener(handler)` or `list.addListSelectionListener(handler)`. Multiple listeners can register on the same source.
2. **Event generation:** A user action—clicking a `JButton`, pressing Enter in a `JTextField`, or toggling a `JCheckBox`—changes the component's state.
3. **Object creation and dispatch:** Swing instantiates an event object carrying interaction details (such as `ActionEvent`, `ItemEvent`, or `ListSelectionEvent`) and delivers it on the Event Dispatch Thread to all registered listeners.
4. **Callback execution and removal:** Each listener runs its callback (`actionPerformed()`, `itemStateChanged()`, or `valueChanged()`). Multi-method interfaces like `MouseListener` and `KeyListener` pair with **adapter classes** (`MouseAdapter`, `KeyAdapter`) so code overrides only needed methods. Listeners can unsubscribe anytime with `removeTypeListener(listener)`.

For example, attaching an `ActionListener` to a `JButton` runs `actionPerformed(ActionEvent e)` on each click, whereas a `JCheckBox` notifies an `ItemListener` through `itemStateChanged(ItemEvent e)`.

</details>

<details>
<summary>

**Q8(b)** · <span class="pyq-badge medium">5 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Nov 2025, Class Test-II (CSE)

Write a program, to specify the name of the source file and the destination file and copy the contents of file from source to destination.

</summary>

To copy any text or binary file safely without altering raw bytes, the program reads the source and destination file names with `Scanner` and transfers data using `FileInputStream` and `FileOutputStream` wrapped in buffered streams.

```java
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.util.Scanner;

public class FileCopyDemo {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter source file name: ");
        String sourcePath = sc.nextLine();
        System.out.print("Enter destination file name: ");
        String destPath = sc.nextLine();

        try (BufferedInputStream in = new BufferedInputStream(new FileInputStream(sourcePath));
             BufferedOutputStream out = new BufferedOutputStream(new FileOutputStream(destPath))) {
            int byteRead;
            while ((byteRead = in.read()) != -1) {
                out.write(byteRead);
            }
            System.out.println("File copied successfully.");
        } catch (IOException e) {
            System.out.println("Error copying file: " + e.getMessage());
        }
    }
}
```

**Line-by-line explanation:**

- **Input paths:** `Scanner(System.in)` reads `sourcePath` and `destPath` using `nextLine()` so file paths with spaces work properly.
- **Stream setup (`try-with-resources`):** `FileInputStream` opens the source file and `FileOutputStream` creates or overwrites the destination file. Wrapping them in `BufferedInputStream` and `BufferedOutputStream` buffers bytes in memory (8 KB by default) to reduce operating-system calls, and `try-with-resources` closes both streams automatically when the block finishes.
- **Copy loop:** `in.read()` returns the next byte as an `int` (`0` to `255`) or `-1` at end-of-file. Storing the result in `int byteRead` instead of `byte` prevents a valid `0xFF` byte from looking like `-1`. Each read byte is passed to `out.write(byteRead)`.
- **Trace and error handling:** For a source file containing `"Hi"`, the loop reads `72`, writes `72`, reads `105`, writes `105`, then receives `-1` and exits, printing `"File copied successfully."`. Any missing file or permission failure is caught by `IOException`.

</details>

## Sep 2025, Class Test-I (CSE)

### Part A

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

Does a short-circuit operator always evaluate both of its operands?

</summary>

No, a **short-circuit operator** (`&&` or `||`) does not always evaluate both operands. It stops as soon as the left-hand operand alone determines the overall `boolean` result, skipping the right-hand operand to avoid unnecessary work or runtime errors. In `a && b`, if `a` is `false`, `b` is skipped; in `a || b`, if `a` is `true`, `b` is skipped. For example, in `scores != null && scores.length > 0`, a `null` reference never evaluates `scores.length`.

</details>

<details>
<summary>

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

When must an instance variable or method be accessed through an object reference using the dot operator? When can a variable or method be used directly?

</summary>

An instance variable or method must be accessed through an **object reference** and the **dot operator** whenever the code has no implicit current instance—such as from another class or inside a `static` method like `main` (for example, `emp.getName()`). Inside an instance method or constructor of the same class, instance variables and methods can be used directly by name (such as `name` or `computeBonus()`), because Java resolves them on the current `this` object unless shadowed by a local parameter.

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

In class hierarchy, in what order are the constructors executed?

</summary>

In a Java class hierarchy, constructors execute in **superclass-to-subclass order**, starting from `java.lang.Object` down to the instantiated subclass. Because a subclass object contains inherited superclass state, every subclass constructor invokes `super(...)` (explicitly or inserted by the compiler) as its first step, so calls climb up to `Object` and bodies finish top-down. For example, in `Laptop extends Computer extends Device`, `new Laptop()` runs `Device()`, then `Computer()`, and finally `Laptop()`.

</details>

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Sep 2025, Class Test-I (CSE)

What are the advantages of exception handling mechanism?

</summary>

Java's exception handling mechanism allows programs to detect unexpected run-time conditions and recover cleanly instead of terminating abruptly. Its main advantages are separating error-handling code in `catch` blocks from normal workflow in `try` blocks, propagating errors automatically up the call stack to an appropriate caller, and enabling graceful recovery such as logging diagnostics or releasing resources in `finally`. For example, catching an `ArithmeticException` on division by zero lets an application display a warning rather than crashing.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Sep 2025, Class Test-I (CSE)

Name a few java built in exception.

</summary>

Java provides standard built-in exception classes in packages such as `java.lang` and `java.io` to represent common failure conditions, divided into unchecked and checked exceptions. Key unchecked exceptions include `ArithmeticException` (division by zero), `NullPointerException` (dereferencing `null`), `ArrayIndexOutOfBoundsException` (invalid array index), `NumberFormatException` (invalid numeric string parsing), and `IllegalArgumentException` (out-of-range argument). Common checked exceptions include `IOException` (file or stream failure) and `ClassNotFoundException` (missing class during `Class.forName()`). For example, `10 / 0` throws `ArithmeticException` at run time.

</details>

### Part B

<details>
<summary>

**Q2(a)** · <span class="pyq-badge medium">5 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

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

**Q2(b)** · <span class="pyq-badge medium">5 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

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

**Q3(a)** · <span class="pyq-badge medium">5 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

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

**Q3(b)** · <span class="pyq-badge medium">5 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Sep 2025, Class Test-I (CSE)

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

**Q4** · <span class="pyq-badge long">10 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Sep 2025, Class Test-I (CSE)

Discuss about exception handling in detail. With code

</summary>

An **exception** is an object created at run time to represent an abnormal event that disrupts the normal flow of instructions in a program, such as dividing by zero, indexing past the end of an array, or opening a missing file. Without a structured handler, the Java Virtual Machine (JVM) halts the program abruptly and prints a stack trace.

**Why exception handling matters.** Older procedural programs returned sentinel values such as `-1` or `null` to report errors, which cluttered normal logic and made it easy for callers to ignore failures. Java's exception mechanism improves reliability in three ways:
- **Separating error handling from normal logic:** Placing standard execution inside a `try` block and recovery steps inside `catch` blocks keeps business logic clean and readable.
- **Propagating errors up the call stack:** A method that detects an error passes the exception object upward automatically until a caller with enough context handles it.
- **Graceful recovery:** Programs can log diagnostics, inform the user, release open resources, or retry safely instead of crashing.

**The Java exception hierarchy.** Every error and exception inherits from `java.lang.Throwable`, which provides `getMessage()` and `printStackTrace()`. Only `Throwable` subclasses can be thrown or caught.

```mermaid
flowchart TD
    T["java.lang.Throwable"] --> ER["java.lang.Error (JVM failures)"]
    T --> EX["java.lang.Exception (Recoverable conditions)"]
    ER --> OOM["OutOfMemoryError / StackOverflowError"]
    EX --> CHK["Checked Exceptions (IOException, ClassNotFoundException)"]
    EX --> RE["java.lang.RuntimeException (Unchecked)"]
    RE --> UNK["ArithmeticException, NullPointerException"]
```

- **Error:** Serious JVM or environment failures such as `OutOfMemoryError` or `StackOverflowError` that applications normally cannot recover from.
- **Exception:** Recoverable conditions that a program can anticipate and handle.
- **Checked exceptions:** Direct subclasses of `Exception` outside `RuntimeException`, such as `IOException` and `ClassNotFoundException`. The compiler (`javac`) requires the programmer either to handle them with `try-catch` or to declare them with `throws`.
- **Unchecked exceptions:** Subclasses of `RuntimeException` and `Error`, such as `ArithmeticException`, `NullPointerException`, `ArrayIndexOutOfBoundsException`, `NumberFormatException`, and `IllegalArgumentException`. They usually indicate programming bugs and are checked only at run time.

**How Java handles exceptions.** Java coordinates error handling using five keywords:
- **`try` and `catch`:** Code that may fail runs inside `try`. When an exception occurs, the JVM exits the `try` block immediately and checks `catch` blocks from top to bottom, entering the first matching handler. Handlers must be ordered from most specific subclass to most general superclass; placing `catch (Exception e)` before `catch (ArithmeticException e)` causes a compile-time error.
- **`finally`:** Placed after `try` or `catch`, this block always runs whether an exception occurred or not (even when `return` executes, unless `System.exit(0)` stops the JVM). It releases resources such as open files or database connections, while `try-with-resources` automatically closes `AutoCloseable` objects.
- **`throw` and `throws`:** Inside a method body, `throw` explicitly raises an exception instance. In a method signature, `throws` declares checked exceptions that the method passes to its caller. Applications can also define custom checked or unchecked exceptions by extending `Exception` or `RuntimeException`, or wrap and rethrow caught exceptions using `initCause()` or `super(message, cause)`.

**Code example.** The following program demonstrates `try`, multiple `catch` blocks, `finally`, `throw`, `throws`, and a custom exception.

```java title="ExceptionHandlingDemo.java"
import java.io.IOException;

class InvalidInputException extends Exception {
    public InvalidInputException(String message) {
        super(message);
    }
}

public class ExceptionHandlingDemo {
    static int dividePositive(int a, int b) throws InvalidInputException, IOException {
        if (b < 0) {
            throw new InvalidInputException("Divisor cannot be negative: " + b);
        }
        if (a == 999) {
            throw new IOException("Simulated I/O log failure");
        }
        return a / b;
    }

    public static void main(String[] args) {
        try {
            int result = dividePositive(20, 0);
            System.out.println("Result = " + result);
        } catch (ArithmeticException e) {
            System.out.println("Caught arithmetic error: " + e.getMessage());
        } catch (InvalidInputException | IOException e) {
            System.out.println("Caught checked error: " + e.getMessage());
        } finally {
            System.out.println("Cleanup in finally block always runs.");
        }
    }
}
```

**Execution trace.** Inside `main()`, `dividePositive(20, 0)` passes both checks and evaluates `20 / 0`, which throws an unchecked `ArithmeticException`. The first `catch` block matches it and prints `Caught arithmetic error: / by zero`. Control then enters `finally` and prints `Cleanup in finally block always runs.` Calling `dividePositive(20, -4)` instead throws the custom checked `InvalidInputException`, which skips the first handler, matches the multi-catch block, and still executes `finally`.

**Conclusion.** By combining a clear `Throwable` hierarchy with `try`, `catch`, `finally`, `throw`, and `throws`, Java separates error recovery from normal program flow and keeps applications robust against runtime failures.

</details>

## Dec 2024 / Jan 2025, Main (CSE)

<details>
<summary>

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2024 / Jan 2025, Main (CSE)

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

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2024 / Jan 2025, Main (CSE)

How many ways can a thread be created. Write down the examples using code snippets.

</summary>

A thread in Java can be created in **two ways**: by extending the `java.lang.Thread` class or by implementing the `java.lang.Runnable` interface.

```java
// 1. Extending Thread
class CounterThread extends Thread {
    @Override
    public void run() {
        System.out.println("Running in: " + Thread.currentThread().getName());
    }
}

// 2. Implementing Runnable
class WorkerTask implements Runnable {
    @Override
    public void run() {
        System.out.println("Task running in: " + Thread.currentThread().getName());
    }
}

public class ThreadCreationDemo {
    public static void main(String[] args) {
        CounterThread t1 = new CounterThread();
        Thread t2 = new Thread(new WorkerTask());
        t1.start();
        t2.start();
    }
}
```

In both approaches, overriding `run()` defines the thread's task, while calling `start()` allocates a new call stack and launches concurrent execution. Implementing `Runnable` is preferred because the class can still extend another superclass.

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2024 / Jan 2025, Main (CSE)

What is the important difference between the List implementations, ArrayList and Vector.

</summary>

Both `ArrayList` and `Vector` implement `List` using dynamic arrays, differing mainly in thread synchronization and growth policy.

| Property | `ArrayList` | `Vector` |
|---|---|---|
| Synchronization | Non-synchronized (faster) | Synchronized per method |
| Capacity growth | Grows by 50% | Doubles (100%) or `capacityIncrement` |
| Cursors | `Iterator`, `ListIterator` | `Enumeration`, `Iterator`, `ListIterator` |
| Status | Modern Java 1.2 class | Legacy Java 1.0 class |

Use `ArrayList` for standard single-threaded applications, and reserve `Vector` only for legacy code requiring method-level synchronization.

</details>

<details>
<summary>

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Unit 5: Swing Components and Java Servlets · Dec 2024 / Jan 2025, Main (CSE)

What do you understand about the MVC pattern applicable to java swing GUI models

</summary>

Java Swing adapts classical MVC into a **model-delegate** (modified MVC) architecture. Because user input depends closely on how a widget is rendered, Swing merges the View and Controller into a single **UI delegate** (`ComponentUI`), while storing component state in a separate **Model** object. When the user interacts with a widget, the UI delegate updates the model, and the model notifies the delegate to repaint. For example, `JTextField` stores its text in a `PlainDocument` model while its UI delegate handles typing and rendering.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2024 / Jan 2025, Main (CSE)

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

**Q1(f)** · <span class="pyq-badge short">2 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2024 / Jan 2025, Main (CSE)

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

<details>
<summary>

**Q2(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2024 / Jan 2025, Main (CSE)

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

**Q2(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 1: OOP Principles, Java Fundamentals, Inheritance, and Polymorphism · Dec 2024 / Jan 2025, Main (CSE)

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

<details>
<summary>

**Q3(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2024 / Jan 2025, Main (CSE)

Describe the Checked and Unchecked Exceptions by providing an example for each of them. Mention any 2 differences.

</summary>

Java classifies exceptions into **checked** and **unchecked** categories based on whether the compiler (`javac`) forces the program to handle them before compilation succeeds. Both inherit from `java.lang.Throwable`, with `Exception` representing recoverable application conditions and `Error` representing serious JVM failures.

**Checked Exceptions.** Any direct or indirect subclass of `java.lang.Exception` other than `RuntimeException` is a checked exception. The compiler verifies at compile time that code capable of throwing a checked exception either handles it inside a `try-catch` block or declares it in the method signature using `throws`. Checked exceptions model external failures outside the program's direct control, such as a missing file (`IOException`) or a missing dynamically loaded class (`ClassNotFoundException`).

```java
import java.io.FileReader;
import java.io.IOException;

public class CheckedExample {
    public static void main(String[] args) {
        try (FileReader reader = new FileReader("data.txt")) {
            System.out.println("Opened file, first char code: " + reader.read());
        } catch (IOException e) {
            System.out.println("Checked exception handled: " + e.getMessage());
        }
    }
}
```

**Unchecked Exceptions.** Subclasses of `java.lang.RuntimeException` (and `java.lang.Error`) are unchecked exceptions. The compiler does not require `try-catch` or `throws` declarations for them because they usually stem from programming logic defects that should be fixed rather than caught everywhere, such as dividing by zero (`ArithmeticException`), dereferencing `null` (`NullPointerException`), or parsing invalid text (`NumberFormatException`).

```java
public class UncheckedExample {
    public static void main(String[] args) {
        int numerator = 10, denominator = 0;
        // Compiles without try-catch; throws ArithmeticException at run time
        System.out.println(numerator / denominator);
    }
}
```

**Key Differences.**

| Feature | Checked Exception | Unchecked Exception |
|---|---|---|
| Base class | `Exception` (excluding `RuntimeException`) | `RuntimeException` or `Error` |
| Compile-time rule | Must be caught or declared with `throws` | No `try-catch` or `throws` required |
| Typical cause | External failures (files, streams, missing classes) | Logic bugs (bad index, `null` reference, zero divisor) |
| Common examples | `IOException`, `ClassNotFoundException` | `ArithmeticException`, `NullPointerException` |

**When to use which.** Use checked exceptions when a caller can reasonably recover from an external failure, and reserve unchecked exceptions for violated preconditions or programming bugs.

</details>

<details>
<summary>

**Q3(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2024 / Jan 2025, Main (CSE)

Using the PrintWriter Class, develop a program to save the contents provided within the program itself.

</summary>

The `java.io.PrintWriter` class writes human-readable character data to a destination file using convenient methods such as `print()`, `println()`, and `printf()`. When the text to be stored is already defined inside the program as strings, arrays, or variables, `PrintWriter` wrapped around a `BufferedWriter` and `FileWriter` saves that internal data directly to disk with minimal overhead.

```java
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;

public class SaveInternalContent {
    public static void main(String[] args) {
        String title = "Java Unit 3 Summary";
        String[] lines = {
            "1. PrintWriter formats text for character output.",
            "2. BufferedWriter reduces disk write calls.",
            "3. try-with-resources closes streams automatically."
        };
        int totalTopics = lines.length;

        try (PrintWriter writer = new PrintWriter(
                new BufferedWriter(new FileWriter("summary.txt")))) {

            writer.println(title);
            writer.println("-------------------");

            for (String line : lines) {
                writer.println(line);
            }

            writer.print("Total topics saved: ");
            writer.printf("%d%n", totalTopics);

            if (writer.checkError()) {
                System.out.println("Write failed while saving content.");
            } else {
                System.out.println("Content saved to summary.txt successfully.");
            }
        } catch (IOException e) {
            System.out.println("Unable to open file: " + e.getMessage());
        }
    }
}
```

**Defining in-program content.** Inside `main()`, `title`, the `String[]` array `lines`, and `totalTopics` hold all data directly in memory without reading from the keyboard or another file.

**Opening the layered stream.** `FileWriter("summary.txt")` connects to the target file (creating or overwriting it), `BufferedWriter` batches character writes in an 8192-character memory buffer, and `PrintWriter` provides formatted text methods. Declaring `writer` in `try-with-resources` guarantees automatic flushing and closing when execution leaves the `try` block.

**Writing and verifying output.** First, `writer.println(title)` and a separator line are written, each ending with a newline. Next, the enhanced `for` loop writes every element of `lines` on its own line. Then `writer.print(...)` writes the label without a newline, and `writer.printf("%d%n", totalTopics)` appends the integer count and a line break. Finally, `writer.checkError()` verifies that no write failure occurred, because `PrintWriter` suppresses `IOException` inside its write methods while `catch (IOException e)` handles failures when opening or closing the file.

**Resulting file trace.** Running the program creates `summary.txt` containing:

```text
Java Unit 3 Summary
-------------------
1. PrintWriter formats text for character output.
2. BufferedWriter reduces disk write calls.
3. try-with-resources closes streams automatically.
Total topics saved: 3
```

</details>

<details>
<summary>

**Q4(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2024 / Jan 2025, Main (CSE)

Using StringTokenizer class, display all the tokens by splitting them into protocol, host-name, port , path and searchword of the given address.
For example: String, address = "http://www.gallant.com:8080/Find?noble";
Format is: protocol: // hostname [ : port ] / path [ ? searchwords ]

</summary>

**Idea.** The `java.util.StringTokenizer` class splits a string into sequential tokens using single-character delimiters. For the format `protocol: // hostname [ : port ] / path [ ? searchwords ]`, passing `":/?"` as the delimiter set separates every component, while passing `true` as the third argument returns each delimiter token so optional `port` and `searchwords` fields are identified accurately.

```java
import java.util.StringTokenizer;

public class AddressTokenizer {
    public static void main(String[] args) {
        String address = "http://www.gallant.com:8080/Find?noble";
        StringTokenizer st = new StringTokenizer(address, ":/?", true);

        String protocol = st.nextToken();
        st.nextToken(); // ':'
        st.nextToken(); // '/'
        st.nextToken(); // '/'
        String hostname = st.nextToken();

        String port = "Not specified";
        String path = "";
        String searchwords = "Not specified";

        while (st.hasMoreTokens()) {
            String delim = st.nextToken();
            if (delim.equals(":") && st.hasMoreTokens()) {
                port = st.nextToken();
            } else if (delim.equals("/") && st.hasMoreTokens()) {
                String segment = st.nextToken();
                path = path.isEmpty() ? segment : path + "/" + segment;
            } else if (delim.equals("?") && st.hasMoreTokens()) {
                searchwords = st.nextToken();
            }
        }

        System.out.println("Protocol    : " + protocol);
        System.out.println("Hostname    : " + hostname);
        System.out.println("Port        : " + port);
        System.out.println("Path        : " + path);
        System.out.println("Searchwords : " + searchwords);
    }
}
```

```text
Protocol    : http
Hostname    : www.gallant.com
Port        : 8080
Path        : Find
Searchwords : noble
```

**Trace on the sample address.**

1. Calling `new StringTokenizer(address, ":/?", true)` treats `:`, `/`, and `?` as independent single-character delimiters (unlike the one-argument constructor that splits only on whitespace) and retains each delimiter character as a token.
2. The first `nextToken()` call reads `"http"` into `protocol`. The next three `nextToken()` calls consume `":"`, `"/"`, and `"/"`, and the fifth call reads `"www.gallant.com"` into `hostname`.
3. The `while (st.hasMoreTokens())` loop inspects each remaining delimiter before reading the value that follows it. First it reads `":"` and assigns `"8080"` to `port`. Next it reads `"/"` and assigns `"Find"` to `path`, appending further segments with `"/"` if a deeper path is given. Finally it reads `"?"` and assigns `"noble"` to `searchwords`.
4. Every call to `nextToken()` advances the internal cursor and decreases `countTokens()` by one until `hasMoreTokens()` returns `false`.

**Why `returnDelims` is used.** Passing `true` handles URLs where the optional port or search word is omitted, because the preceding delimiter (`:` or `?`) tells the loop which field follows. If all five components are always present, `new StringTokenizer(address, ":/?")` skips consecutive delimiters such as `://` automatically and yields all five tokens in five consecutive `nextToken()` calls.

</details>

<details>
<summary>

**Q4(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · <span class="pyq-badge hot">Asked 2 times</span> Dec 2024 / Jan 2025, Main (CSE), Dec 2024 / Jan 2025, Main (CSE)

Write down the interface hierarchy of the Collection interface using a neat sketch. Write down all of the concrete class implementations available in the hierarchy with their salient characteristics.

</summary>

**Interface hierarchy.** Every standard single-element container in `java.util` descends from `Iterable` and `Collection`, separating behavior contracts from storage implementations. Key-value `Map` types sit in a separate hierarchy and do not extend `Collection`.

```mermaid
flowchart TD
    I["Iterable"] --> C["Collection"]
    C --> L["List"]
    C --> S["Set"]
    S --> SS["SortedSet"]
    SS --> NS["NavigableSet"]
    C --> Q["Queue"]
    Q --> D["Deque"]
```

- **`Iterable`:** root interface exposing `iterator()` to support enhanced `for-each` traversal.
- **`Collection`:** base contract for element groups defining `add()`, `remove()`, `size()`, and `clear()`.
- **`List`:** ordered, index-based sequence permitting duplicate elements and positional access.
- **`Set`, `SortedSet`, and `NavigableSet`:** enforce unique elements; `SortedSet` adds ascending order and `NavigableSet` adds closest-match lookup methods.
- **`Queue` and `Deque`:** represent waiting lines, supporting FIFO processing in `Queue` and double-ended operations in `Deque`.

**Concrete class implementations.**

| Class | Interface(s) | Salient characteristics |
|---|---|---|
| `ArrayList` | `List` | Resizable array growing by 50%; unsynchronized; $O(1)$ random access `get(i)`; $O(n)$ middle shifts; allows `null` |
| `LinkedList` | `List`, `Deque` | Doubly linked node chain; unsynchronized; $O(1)$ head/tail insertion; $O(n)$ indexed access; allows `null` |
| `Vector` | `List` | Legacy synchronized resizable array; doubles capacity by default; supports `Enumeration` and `Iterator` |
| `Stack` | `List` (extends `Vector`) | Legacy synchronized LIFO container adding `push()`, `pop()`, and `peek()` |
| `HashSet` | `Set` | Backed by a `HashMap` hash table; unordered; $O(1)$ average lookup; permits one `null` |
| `LinkedHashSet` | `Set` | Hash table paired with a doubly linked list; preserves insertion order; $O(1)$ average lookup |
| `TreeSet` | `NavigableSet` | Backed by a `TreeMap` Red-Black tree; sorted ascending order; $O(\log n)$ operations; rejects `null` |
| `PriorityQueue` | `Queue` | Binary heap ordering elements by natural order or `Comparator`; $O(\log n)$ insertion/removal; rejects `null` |
| `ArrayDeque` | `Deque` | Resizable circular array; faster than `Stack` and `LinkedList` for uncontended stacks/queues; rejects `null` |

</details>

<details>
<summary>

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 4: AWT GUI, Event Handling, Applets, and JDBC · Dec 2024 / Jan 2025, Main (CSE)

Why are the Layout managers important in GUI development. Describe all of the Layout managers used in swing development.

</summary>

**Importance of Layout Managers**

Hardcoding pixel coordinates with `setBounds()` breaks a GUI whenever a user resizes the window, switches screen resolution, or runs on an OS with different font metrics and native borders. **Layout managers** solve this by querying each child's preferred and minimum sizes at runtime and recalculating positions automatically on resize, ensuring portable alignment without manual coordinate math.

**Layout Managers Used in Swing Development**

Swing (`javax.swing`) supports the standard `java.awt` layout managers alongside Swing-specific managers in `javax.swing`:

- **`FlowLayout`:** Arranges components left-to-right in wrapping rows, honoring each child's preferred size and alignment (`LEFT`, `CENTER`, `RIGHT`); default for `JPanel`.
- **`BorderLayout`:** Divides a container into five regions (`NORTH`, `SOUTH`, `EAST`, `WEST`, `CENTER`), holding one component per region while `CENTER` stretches to fill remaining space; default for `JFrame` and `JDialog` content panes.
- **`GridLayout`:** Arranges components in a uniform `rows` by `cols` matrix where every cell has identical width and height regardless of preferred size.
- **`CardLayout`:** Stacks panels in one region so only one card shows at a time, switching via `show()`, `next()`, or `previous()`.
- **`GridBagLayout`:** Places components on a flexible grid using `GridBagConstraints`, allowing cells to span multiple rows or columns and expand unevenly via weights.
- **`BoxLayout`:** A Swing manager that aligns widgets along one axis (`X_AXIS` or `Y_AXIS`) without wrapping lines.
- **`GroupLayout` and `SpringLayout`:** `GroupLayout` arranges widgets hierarchically along horizontal and vertical axes (common in GUI builders), while `SpringLayout` binds explicit edge-to-edge distance constraints between components.
- **`OverlayLayout`:** Stacks components along the z-axis directly on top of one another using alignment points.

**Combining Layouts**

Real Swing windows typically nest containers: a `JFrame` keeps `BorderLayout` for overall structure while placing a `JPanel` with `FlowLayout` in `NORTH` for toolbar controls. Choosing the right manager keeps Swing interfaces adaptable across screen sizes and platforms.

</details>

<details>
<summary>

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 5: Swing Components and Java Servlets · Dec 2024 / Jan 2025, Main (CSE)

Using java swing GUI, develop a program to form a pattern of series of 5 terms where each term is separated by a comma( ',') from the provided seed and the step/increment values. The 1st term is seed value and any of the next term is the sum of step value and the previous term. The GUI will have a total of 4 components: 2 Text Fields, a Button and a Label which should appear in the same order. The first TextField is meant for entering the seed and the second Text field is for step value. When the button is clicked, the series of the pattern should be displayed in the label. [For Example, seed is 8 and the step is 4, the pattern would look like as: 8, 12, 16, 20, 24]

</summary>

The Swing application below creates a window containing two `JTextField` inputs, one `JButton`, and one `JLabel` added in that exact order, and updates the label with a five-term arithmetic series when the button is clicked.

```java
import java.awt.FlowLayout;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

public class SeriesPatternGUI {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> createAndShowGui());
    }

    private static void createAndShowGui() {
        JFrame frame = new JFrame("Series Pattern Generator");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setLayout(new FlowLayout(FlowLayout.LEFT, 10, 15));

        JTextField seedField = new JTextField(8);
        JTextField stepField = new JTextField(8);
        JButton generateBtn = new JButton("Generate Series");
        JLabel resultLabel = new JLabel("Series output");

        generateBtn.addActionListener(e -> {
            try {
                int seed = Integer.parseInt(seedField.getText().trim());
                int step = Integer.parseInt(stepField.getText().trim());

                StringBuilder series = new StringBuilder();
                int term = seed;
                for (int i = 0; i < 5; i++) {
                    if (i > 0) {
                        series.append(", ");
                    }
                    series.append(term);
                    term += step;
                }
                resultLabel.setText(series.toString());
            } catch (NumberFormatException ex) {
                resultLabel.setText("Enter valid integers");
            }
        });

        frame.add(seedField);
        frame.add(stepField);
        frame.add(generateBtn);
        frame.add(resultLabel);

        frame.setSize(450, 130);
        frame.setVisible(true);
    }
}
```

**GUI initialization and component order.** `SwingUtilities.invokeLater(...)` schedules `createAndShowGui()` on Swing's Event Dispatch Thread so components are built safely. The `JFrame` uses `FlowLayout` to arrange its four components from left to right in the required order: `seedField`, `stepField`, `generateBtn`, and `resultLabel`.

**Event handling and series logic.** Registering an `ActionListener` with `generateBtn.addActionListener(...)` runs the handler whenever the button is clicked. Inside the handler, `getText().trim()` reads both text fields and `Integer.parseInt(...)` converts them to integers. A `for` loop runs five times starting with `term = seed`, appending `", "` before every term after the first, and adding `step` to `term` on each iteration. A `try-catch` block catches `NumberFormatException` if non-numeric input is entered.

**Execution trace.** Suppose the user enters `8` in the first text field and `4` in the second text field, then clicks the button:
- Iteration `i = 0`: appends `8`, then `term` becomes `12`.
- Iteration `i = 1`: appends `", 12"`, then `term` becomes `16`.
- Iteration `i = 2`: appends `", 16"`, then `term` becomes `20`.
- Iteration `i = 3`: appends `", 20"`, then `term` becomes `24`.
- Iteration `i = 4`: appends `", 24"`, then `term` becomes `28`.

Finally, `resultLabel.setText(series.toString())` displays `8, 12, 16, 20, 24` inside the label. Keeping only these four controls on the frame satisfies the exact component-count requirement while handling invalid input cleanly.

</details>

<details>
<summary>

**Q6(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2024 / Jan 2025, Main (CSE)

Develop a program to serialize the Student Object state. Address is a POJO Class with the fields: HNo, streetName, city, pin. A Student is also a POJO Class with the fields: name, RNo, specialization, address where address is the reference object of Address. Assume the applicable data types.

</summary>

**Overview.** In Java, saving an object's runtime state to a byte stream requires implementing the `java.io.Serializable` marker interface. Because a `Student` instance holds a reference to an `Address` object, `ObjectOutputStream` recursively traverses the entire **object graph** during serialization and writes both objects into the same stream while preserving shared references. If either `Student` or `Address` fails to implement `Serializable`, `writeObject()` throws a `NotSerializableException`.

**POJO design and data types.** Both classes follow Plain Old Java Object (POJO) conventions with `private` fields, public no-argument and parameterized constructors, and getter and setter methods. In `Address`, `HNo`, `streetName`, and `city` use `String` to support alphanumeric door numbers and names, while `pin` uses `int` for the postal code. In `Student`, `name` and `specialization` use `String`, `RNo` uses `int` for the numeric roll number, and `address` holds the `Address` reference. Both classes declare `private static final long serialVersionUID = 1L;` so compatible class updates do not trigger `InvalidClassException` when reading previously saved files.

**Program to serialize and deserialize `Student` and `Address`.**

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;

class Address implements Serializable {
    private static final long serialVersionUID = 1L;
    private String HNo;
    private String streetName;
    private String city;
    private int pin;

    public Address() {}

    public Address(String HNo, String streetName, String city, int pin) {
        this.HNo = HNo;
        this.streetName = streetName;
        this.city = city;
        this.pin = pin;
    }

    public String getHNo() { return HNo; }
    public void setHNo(String HNo) { this.HNo = HNo; }
    public String getStreetName() { return streetName; }
    public void setStreetName(String streetName) { this.streetName = streetName; }
    public String getCity() { return city; }
    public void setCity(String city) { this.city = city; }
    public int getPin() { return pin; }
    public void setPin(int pin) { this.pin = pin; }

    @Override
    public String toString() {
        return HNo + ", " + streetName + ", " + city + " - " + pin;
    }
}

class Student implements Serializable {
    private static final long serialVersionUID = 1L;
    private String name;
    private int RNo;
    private String specialization;
    private Address address;

    public Student() {}

    public Student(String name, int RNo, String specialization, Address address) {
        this.name = name;
        this.RNo = RNo;
        this.specialization = specialization;
        this.address = address;
    }

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public int getRNo() { return RNo; }
    public void setRNo(int RNo) { this.RNo = RNo; }
    public String getSpecialization() { return specialization; }
    public void setSpecialization(String specialization) { this.specialization = specialization; }
    public Address getAddress() { return address; }
    public void setAddress(Address address) { this.address = address; }

    @Override
    public String toString() {
        return "Roll No: " + RNo + ", Name: " + name + ", Specialization: "
                + specialization + ", Address: [" + address + "]";
    }
}

public class StudentSerializationDemo {
    public static void main(String[] args) {
        Address addr = new Address("12-4-88", "MG Road", "Hyderabad", 500007);
        Student s1 = new Student("Aarav", 101, "AIML", addr);

        try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.ser"))) {
            out.writeObject(s1);
            System.out.println("Student object serialized to student.ser");
        } catch (IOException e) {
            e.printStackTrace();
        }

        try (ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.ser"))) {
            Student restored = (Student) in.readObject();
            System.out.println("Deserialized: " + restored);
        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

**Explanation.** In `main()`, `ObjectOutputStream` wraps `FileOutputStream` inside a `try-with-resources` block, and `out.writeObject(s1)` writes `s1` along with its referenced `Address` instance into `student.ser`. Closing the stream automatically releases the underlying file handle. Next, `ObjectInputStream` wraps `FileInputStream`, and `in.readObject()` reconstructs both the `Student` and `Address` objects from the byte stream; during deserialization, the JVM allocates memory directly and runs only the no-argument constructor of `Object`, the nearest non-`Serializable` superclass, rather than the constructors of `Student` or `Address`. Finally, casting the returned `Object` back to `Student` and printing `restored` confirms that all fields, including the nested `address`, are restored accurately.

</details>

<details>
<summary>

**Q6(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · Dec 2024 / Jan 2025, Main (CSE)

What is an Object Graph that is applicable to serialization. How is it achieved that the given object variables NOT get serialized from the plain object.

</summary>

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

</details>

<details>
<summary>

**Q7(a)** · <span class="pyq-badge medium">6 marks</span> · Unit 3: Collections Framework, Utility Classes, and Java I/O · <span class="pyq-badge hot">Asked 2 times</span> Dec 2024 / Jan 2025, Main (CSE), Dec 2024 / Jan 2025, Main (CSE)

Write down the interface hierarchy of the Collection interface using a neat sketch. Write down all of the concrete class implementations available in the hierarchy with their salient characteristics.

</summary>

**Interface hierarchy.** Every standard single-element container in `java.util` descends from `Iterable` and `Collection`, separating behavior contracts from storage implementations. Key-value `Map` types sit in a separate hierarchy and do not extend `Collection`.

```mermaid
flowchart TD
    I["Iterable"] --> C["Collection"]
    C --> L["List"]
    C --> S["Set"]
    S --> SS["SortedSet"]
    SS --> NS["NavigableSet"]
    C --> Q["Queue"]
    Q --> D["Deque"]
```

- **`Iterable`:** root interface exposing `iterator()` to support enhanced `for-each` traversal.
- **`Collection`:** base contract for element groups defining `add()`, `remove()`, `size()`, and `clear()`.
- **`List`:** ordered, index-based sequence permitting duplicate elements and positional access.
- **`Set`, `SortedSet`, and `NavigableSet`:** enforce unique elements; `SortedSet` adds ascending order and `NavigableSet` adds closest-match lookup methods.
- **`Queue` and `Deque`:** represent waiting lines, supporting FIFO processing in `Queue` and double-ended operations in `Deque`.

**Concrete class implementations.**

| Class | Interface(s) | Salient characteristics |
|---|---|---|
| `ArrayList` | `List` | Resizable array growing by 50%; unsynchronized; $O(1)$ random access `get(i)`; $O(n)$ middle shifts; allows `null` |
| `LinkedList` | `List`, `Deque` | Doubly linked node chain; unsynchronized; $O(1)$ head/tail insertion; $O(n)$ indexed access; allows `null` |
| `Vector` | `List` | Legacy synchronized resizable array; doubles capacity by default; supports `Enumeration` and `Iterator` |
| `Stack` | `List` (extends `Vector`) | Legacy synchronized LIFO container adding `push()`, `pop()`, and `peek()` |
| `HashSet` | `Set` | Backed by a `HashMap` hash table; unordered; $O(1)$ average lookup; permits one `null` |
| `LinkedHashSet` | `Set` | Hash table paired with a doubly linked list; preserves insertion order; $O(1)$ average lookup |
| `TreeSet` | `NavigableSet` | Backed by a `TreeMap` Red-Black tree; sorted ascending order; $O(\log n)$ operations; rejects `null` |
| `PriorityQueue` | `Queue` | Binary heap ordering elements by natural order or `Comparator`; $O(\log n)$ insertion/removal; rejects `null` |
| `ArrayDeque` | `Deque` | Resizable circular array; faster than `Stack` and `LinkedList` for uncontended stacks/queues; rejects `null` |

</details>

<details>
<summary>

**Q7(b)** · <span class="pyq-badge medium">6 marks</span> · Unit 2: Interfaces, Packages, Exception Handling, and Multithreading · Dec 2024 / Jan 2025, Main (CSE)

What do you understand about Concurrency problems. How can such problems be addressed.

</summary>

**Concurrency problems** arise in multithreaded Java programs when multiple threads access and modify shared mutable objects without coordination. Because the operating system scheduler can pause and resume threads between bytecode instructions and CPU cores cache variables locally, unsynchronized execution causes unpredictable, timing-dependent failures.

**Main concurrency problems.**
- **Race conditions:** Two or more threads execute non-atomic read-modify-write sequences (such as `count++` or `balance = balance + amount`) concurrently, so the final result depends on thread interleaving and updates are lost.
- **Inconsistent shared state:** Concurrent writes overwrite each other or expose partially updated fields, violating invariants such as keeping an account balance non-negative.
- **Memory visibility issues:** One thread updates a variable in its CPU core cache, while another thread continues reading a stale cached value because no synchronization boundary flushed the change to main memory.

**How concurrency problems are addressed in Java.**
1. **Synchronization using intrinsic monitor locks:** Every Java object holds a built-in monitor lock. Marking an instance method `synchronized` locks `this`, marking a `static` method `synchronized` locks the `Class` object, and a `synchronized (lockObject)` block guards only the critical section. Synchronization guarantees both mutual exclusion (one thread inside the critical section at a time) and memory visibility across threads.
2. **Inter-thread communication:** When a thread must wait for a condition (such as sufficient funds in an ATM account), calling `wait()` inside a `synchronized` `while` loop releases the lock safely without busy waiting until another thread updates state and invokes `notify()` or `notifyAll()`.
3. **Deadlock prevention:** When acquiring multiple locks, assigning a global numeric ID order and always locking the lower ID first eliminates circular wait.

```java title="SafeCounter.java"
class SafeCounter {
    private int count = 0;
    private final Object lock = new Object();

    public void increment() {
        synchronized (lock) {
            count++;
        }
    }

    public int getCount() {
        synchronized (lock) {
            return count;
        }
    }
}
```

In `SafeCounter`, the private `lock` monitor ensures that two threads calling `increment()` cannot interleave their reads and writes of `count`, preventing lost updates.

**Conclusion.** Combining `synchronized` methods or blocks for mutual exclusion and visibility, `wait()`/`notifyAll()` for coordination, and ordered locking to prevent deadlocks keeps shared state consistent across concurrent threads.

</details>
