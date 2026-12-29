---
title: "Packages: Creating, Accessing, and Importing"
description: "How Java packages organize classes, resolve via CLASSPATH, and handle imports and name collisions."
---

A **package** in Java groups related classes and interfaces under a shared namespace. Without packages, large projects and libraries would suffer constant class-name clashes, and every file would sit in one flat directory. Packages also enforce encapsulation boundaries alongside Java's [access modifiers](../../unit-1/classes-objects-constructors-and-methods/).

:::note[Definition]
A **Java package** is a hierarchical namespace that organizes related classes and interfaces into matching directories to prevent naming conflicts and control member visibility.
:::

## Creating and compiling a package

Place the `package` statement as the first non-comment line in a source file, using lowercase dot-separated names that mirror the directory tree on disk. Compiling with `javac -d` instructs the compiler to create those nested folders automatically inside the target output directory.

```java title="Calculator.java"
package edu.aiml.math;

public class Calculator {
    public static int square(int n) {
        return n * n;
    }
}
```

```java title="MainApp.java"
package edu.aiml.app;

import edu.aiml.math.Calculator;

public class MainApp {
    public static void main(String[] args) {
        System.out.println(Calculator.square(6));
    }
}
```

```bash title="Terminal"
javac -d out Calculator.java MainApp.java
java -cp out edu.aiml.app.MainApp
```

```text title="Output"
36
```

## Accessing packages and CLASSPATH

Both `javac` and `java` search for packaged `.class` files starting from the roots listed in **CLASSPATH**, which defaults to the current directory `.`. Passing `-cp` on the command line or setting the `CLASSPATH` environment variable points the JVM to custom build directories or `.jar` archives containing the required package hierarchy.

## Importing packages and resolving collisions

An `import` statement appears after `package` and before any class declaration so code can reference external types by simple name instead of typing their full package prefix every time.

- **Single-type import (`import pkg.Class;`):** brings one named class or interface into scope while keeping other types in that package hidden.
- **Wildcard import (`import pkg.*;`):** makes every `public` type directly inside `pkg` visible, without loading subpackages below `pkg`.
- **Static import (`import static java.lang.Math.PI;`):** imports `public static` fields or methods so you can use them without prefixing the class name.

:::caution[Common mistake]
Importing two packages with wildcards when both define the same class name—such as `java.util.*` and `java.sql.*`, which both contain `Date`—causes a compile-time ambiguity error. Resolve the collision by writing a specific single-type import or using the fully qualified name `java.sql.Date`.
:::

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 10 question(s)</summary>

**Q4** · <span class="pyq-badge long">10 marks</span> · Sep 2025, Class Test-I (CSE)

Discuss about exception handling in detail. With code

**Q2(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between abstract class and interface? Write a program to create an abstract class Vehicle with abstract method startEngine() and implement it in Car and Bike sub classes.

**Q3(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Assume an ATM withdrawal scenario, create two threads one that performing withdraw operation continuously and another monitoring low balance on a given account number. Use synchronized block or method on shared balance and throw InsufficientFundsException when balance is less than the withdrawal amount.

**Q7(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program that attempts to convert a string array of mixed values into integers. Use exception handling to skip non-numeric values and continue processing.

**Q3(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Describe the Checked and Unchecked Exceptions by providing an example for each of them. Mention any 2 differences.

**Q7(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What do you understand about Concurrency problems. How can such problems be addressed.

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the use of the 'throws' keyword?

**Q1(b)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

How many ways can a thread be created. Write down the examples using code snippets.

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

What are the advantages of exception handling mechanism?

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Sep 2025, Class Test-I (CSE)

Name a few java built in exception.

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
