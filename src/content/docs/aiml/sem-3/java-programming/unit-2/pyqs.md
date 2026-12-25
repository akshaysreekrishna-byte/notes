---
title: "PYQs: Unit 2: Interfaces, Packages, Exception Handling, and Multithreading"
---

Questions are grouped by marks. Click a question to see its answer.

## Long answer (8 or more marks)

<details>
<summary>

**Q4** · <span class="pyq-badge long">10 marks</span> · Sep 2025, Class Test-I (CSE)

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

## Medium answer (4 to 7 marks)

<details>
<summary>

**Q2(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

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

**Q3(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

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

**Q7(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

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

<details>
<summary>

**Q3(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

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

**Q7(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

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

## Short answer (1 to 3 marks)

<details>
<summary>

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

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

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

What are the advantages of exception handling mechanism?

</summary>

Java's exception handling mechanism allows programs to detect unexpected run-time conditions and recover cleanly instead of terminating abruptly. Its main advantages are separating error-handling code in `catch` blocks from normal workflow in `try` blocks, propagating errors automatically up the call stack to an appropriate caller, and enabling graceful recovery such as logging diagnostics or releasing resources in `finally`. For example, catching an `ArithmeticException` on division by zero lets an application display a warning rather than crashing.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

Name a few java built in exception.

</summary>

Java provides standard built-in exception classes in packages such as `java.lang` and `java.io` to represent common failure conditions, divided into unchecked and checked exceptions. Key unchecked exceptions include `ArithmeticException` (division by zero), `NullPointerException` (dereferencing `null`), `ArrayIndexOutOfBoundsException` (invalid array index), `NumberFormatException` (invalid numeric string parsing), and `IllegalArgumentException` (out-of-range argument). Common checked exceptions include `IOException` (file or stream failure) and `ClassNotFoundException` (missing class during `Class.forName()`). For example, `10 / 0` throws `ArithmeticException` at run time.

</details>

<details>
<summary>

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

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
