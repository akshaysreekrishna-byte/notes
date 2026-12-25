---
title: "Java Buzzwords, Bytecode, and Program Structure"
description: "Java's twelve design buzzwords, bytecode compilation across JVM, JRE, and JDK, application versus applet structure, and command-line arguments."
---

Compiled languages such as C produce machine code tied to one processor and operating system, so executables cannot run elsewhere without recompiling. Java compiles source code into **bytecode**, which a virtual machine translates at run time for any host system.

:::note[Definition]
**Bytecode** is a platform-independent binary instruction set stored in `.class` files and executed by the Java Virtual Machine (JVM), enabling **Write Once, Run Anywhere (WORA)**.
:::

## Bytecode compilation model and JDK, JRE, JVM

Java uses a two-stage execution model that separates compilation from hardware execution. First, `javac` compiles a `.java` source file into `.class` bytecode files. Next, the JVM loads that bytecode, verifies its safety rules, and converts it into native CPU instructions.

```mermaid
flowchart LR
    Src["HelloWorld.java"] -->|"javac"| Byte["HelloWorld.class (Bytecode)"]
    Byte --> Win["JVM on Windows"]
    Byte --> Lin["JVM on Linux"]
    Byte --> Mac["JVM on macOS"]
```

Students often confuse the three layers of the Java platform because each layer wraps the one below it. The table below separates their roles and contents.

| Component | Role | Contents | Used by |
|---|---|---|---|
| JVM | Executes bytecode | Class loader, verifier, interpreter, JIT compiler | End users and developers |
| JRE | Provides runtime environment | JVM plus standard Java class libraries | End users running apps |
| JDK | Builds and runs programs | JRE plus `javac`, `java`, debugger, tools | Java developers |

### Step-by-step execution flow

Every Java application passes through four stages from source file to output.

1. **Source authoring:** you save classes in a `.java` file, matching the filename to any `public` class inside it.
2. **Bytecode compilation:** running `javac` creates one `.class` file per class using platform-neutral opcodes.
3. **Class loading and verification:** the `java` launcher starts the JVM, which loads `.class` bytes and checks for illegal casts or stack overflow.
4. **Interpretation and JIT execution:** the JVM interprets bytecode and uses a **Just-In-Time (JIT)** compiler to compile hot methods into native machine code.

## Java buzzwords

Java's creators summarized the language's design into twelve **buzzwords** covering portability, safety, and concurrency. Examiners often expect all twelve by name alongside their technical cause.

| Buzzword | Technical meaning |
|---|---|
| Simple | Removes explicit pointers, operator overloading, and manual `free` calls to reduce bugs. |
| Object-oriented | Organizes programs around classes and objects rather than standalone global functions. |
| Platform-independent | Compiles `.java` source to universal `.class` bytecode that runs on any JVM. |
| Secured | Runs bytecode through a verifier and sandboxed class loader to block memory corruption. |
| Robust | Enforces strong type checking, structured exception handling, and automatic garbage collection. |
| Architecture-neutral | Keeps primitive sizes fixed (an `int` is always 32 bits) across all processors. |
| Portable | Combines fixed data sizes with a standardized library specification across operating systems. |
| Interpreted | Executes bytecode through the JVM interpreter rather than running raw native binaries directly. |
| High performance | Pairs bytecode interpretation with a JIT compiler that optimizes hot code at run time. |
| Multithreaded | Builds thread creation and monitor synchronization primitives directly into the language and library. |
| Distributed | Ships with networking APIs (`java.net`) to communicate over TCP/IP and HTTP cleanly. |
| Dynamic | Loads classes at run time on demand and inspects types via reflection without recompiling. |

## Java application vs Applet structure

A standalone Java application runs directly on a desktop or server and starts execution at a `main` method. By contrast, a legacy **Applet** runs embedded inside a web browser or `appletviewer` and has no `main` method because the host container drives its lifecycle (see [Applet Basics, Architecture, and Skeleton](../../unit-4/applets-basics-and-lifecycle/) for lifecycle methods and `Graphics` painting).

```java title="WelcomeApp.java"
public class WelcomeApp {
    public static void main(String[] args) {
        System.out.println("Welcome to Java!");
    }
}
```

The `main` signature has five parts that the JVM looks for verbatim before starting the program.

- **`public`:** allows the JVM launcher, which sits outside your package, to invoke `main`.
- **`static`:** lets the JVM call `main` directly on the class before any object instance exists.
- **`void`:** specifies that `main` returns no value to the operating system launcher.
- **`main`:** serves as the fixed entry-point method name recognized by the JVM.
- **`String[] args`:** receives space-separated command-line arguments passed when launching the program.

An Applet instead subclasses `java.applet.Applet` and overrides callback methods such as `paint`. Note that modern browsers and recent JDK releases have deprecated and removed Applet support in favor of standard web applications.

```java title="WelcomeApplet.java"
import java.applet.Applet;
import java.awt.Graphics;

public class WelcomeApplet extends Applet {
    public void paint(Graphics g) {
        g.drawString("Welcome to Applet!", 20, 40);
    }
}
```

The two program structures differ in entry point, host environment, and default security rules.

| Feature | Java Application | Java Applet |
|---|---|---|
| Entry point | `public static void main(String[] args)` | Lifecycle hooks (`init`, `start`, `paint`) |
| Execution host | Standalone JVM via `java` command | Browser plugin or `appletviewer` |
| File access | Allowed under OS permissions | Restricted by default security sandbox |

## Using command-line arguments

When you launch a class with trailing tokens on the terminal, the JVM packs each whitespace-separated token into the `String[] args` array. Because every element arrives as a `String`, numeric inputs must be converted with wrapper methods such as `Integer.parseInt` (see [Data Types, Variables, Operators, Casting, and Control Statements](../data-types-variables-operators-and-control/) for primitive types and conversions).

### Worked example: summing command-line numbers

Suppose you run a class `Adder` from the terminal and pass two integers, `15` and `27`, after the class name. The program reads `args[0]` and `args[1]`, parses both into integers, and prints their sum.

```java title="Adder.java"
public class Adder {
    public static void main(String[] args) {
        if (args.length < 2) {
            System.out.println("Usage: java Adder <num1> <num2>");
            return;
        }
        int first = Integer.parseInt(args[0]);
        int second = Integer.parseInt(args[1]);
        System.out.println("Count: " + args.length);
        System.out.println("Sum: " + (first + second));
    }
}
```

Compile the source file once with `javac`, then invoke the class name without `.class` followed by the arguments.

```bash title="Terminal"
javac Adder.java
java Adder 15 27
```

```text title="Output"
Count: 2
Sum: 42
```

Here `args.length` equals `2`, `args[0]` holds `"15"`, and `args[1]` holds `"27"`. Unlike C or C++, Java does not store the program or class name inside `args[0]`.

:::caution[Common mistake]
Running `java Adder.class` instead of `java Adder`, or reading `args[1]` for the first argument. Pass the class name `Adder` to `java`, and read the first user argument from `args[0]`.
:::

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 15 question(s)</summary>

**Q2(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Explain with an example different types of Inheritance mechanisms.

**Q2(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What are the four principles of Object Oriented Programming. Explain each of them with an example.

**Q2(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Write a Java Program to print factorial of n using Method Recursion. The value of number, n is provided within the program itself.

**Q2(a)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

How do you prevent a method from being overridden? How do you prevent a class from being inherited?

**Q2(b)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

Show how to initialize a one-dimensional array of integers to the value 1 through 5.

**Q3(a)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

How Java implements run-time polymorphism?

**Q3(b)** · <span class="pyq-badge medium">5 marks</span> · Sep 2025, Class Test-I (CSE)

What is the use of inner classes and briefly explain with a code snippet?

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

List any four benefits of Object-Oriented Development.

**Q1(f)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Why Static block? When does the static block gets initialized?

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

How to implement inheritance in a child class. Write down the complete code with an example.

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Address is a POJO class representing the mailing address containing houseNo, streetName and city as fields. Employee class is also a POJO class which contains fields, name, id, designation and address, where address is the reference object of Address. Write down the Employee and Address classes.

**Q1(f)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What is the ternary operator. Write down a code snippet with an example.

**Q1(a)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

Does a short-circuit operator always evaluate both of its operands?

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

When must an instance variable or method be accessed through an object reference using the dot operator? When can a variable or method be used directly?

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

In class hierarchy, in what order are the constructors executed?

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
