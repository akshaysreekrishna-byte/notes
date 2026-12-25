---
title: "Data Types, Variables, Operators, Casting, and Control Statements"
description: "Primitive types, variable scope, type conversion, operators, control flow, and arrays in Java."
---

Every Java variable has a fixed type checked at compile time so the JVM knows how much memory to reserve and which operations are valid. Choosing the right primitive type, conversion rule, and control statement prevents silent precision loss and runtime failures.

## Primitive data types and variable scope

Java defines eight **primitive data types** that store raw values directly rather than object references. Non-primitive types such as `String` (see [Static, Final, Nested Classes, and String Class](../static-final-nested-and-strings/)) and object wrappers (see [Utility Classes: StringTokenizer, BitSet, Dates, Wrappers, and Scanner](../../unit-3/utility-classes-and-scanner/)) behave differently because they hold heap references.

| Type | Size | Range or values | Default (field) | Literal example |
|---|---|---|---|---|
| `byte` | 8 bits | $-128$ to $127$ | `0` | `byte b = 42;` |
| `short` | 16 bits | $-32{,}768$ to $32{,}767$ | `0` | `short s = 1200;` |
| `int` | 32 bits | $-2^{31}$ to $2^{31}-1$ | `0` | `int count = 100;` |
| `long` | 64 bits | $-2^{63}$ to $2^{63}-1$ | `0L` | `long id = 9000000000L;` |
| `float` | 32 bits | IEEE 754 (~7 decimal digits) | `0.0f` | `float rate = 3.5f;` |
| `double` | 64 bits | IEEE 754 (~15 decimal digits) | `0.0d` | `double pi = 3.14159;` |
| `char` | 16 bits | Unicode `\u0000` to `\uffff` | `\u0000` | `char grade = 'A';` |
| `boolean` | JVM-defined | `true` or `false` | `false` | `boolean ok = true;` |

A variable's **scope** determines where its name is visible, while its **lifetime** determines how long its memory exists. Because Java separates stack storage from heap storage, variables fall into three distinct categories.

- **Local variables:** Declared inside a method, constructor, or brace block, they live on the stack only during that block's execution and must be initialized explicitly before reading.
- **Instance variables:** Declared inside a class outside any method, they belong to each object on the heap, receive default values automatically, and persist until the object is garbage-collected.
- **Static variables:** Declared with `static`, they belong to the class itself, initialize when the class loads, and remain in memory until the program exits.

## Type conversion and casting

When values of different types interact, Java applies either automatic **widening** or explicit **narrowing** conversion. Widening preserves the numeric range by moving from a narrower type to a wider one, whereas narrowing requires a cast operator because bits or fractional digits may be dropped.

```mermaid
flowchart LR
  B["byte"] --> S["short"] --> I["int"] --> L["long"] --> F["float"] --> D["double"]
  C["char"] --> I
```

In arithmetic expressions, Java also applies **type promotion** before computing the result. Any operand smaller than `int` (`byte`, `short`, or `char`) is promoted to `int`, and if either operand is `long`, `float`, or `double`, both operands widen to the larger type.

:::caution[Common mistake]
Writing `byte sum = a + b;` when `a` and `b` are `byte` variables causes a compile-time error because `a + b` promotes to `int`. You must cast the parenthesized result as `byte sum = (byte) (a + b);`. Similarly, `double avg = 5 / 2;` yields `2.0` because integer division finishes before widening to `double`.
:::

## Operators and expression evaluation

Java operators build expressions from variables and literals using fixed precedence and associativity rules. Grouping operators by role makes complex expressions easier to read and debug.

| Category | Operators | Purpose |
|---|---|---|
| Arithmetic | `+`, `-`, `*`, `/`, `%`, `++`, `--` | Numeric math, remainder, and increment or decrement |
| Relational | `==`, `!=`, `>`, `<`, `>=`, `<=` | Compare values and produce a `boolean` result |
| Logical | `&&`, `\|\|`, `!` | Combine or negate `boolean` conditions |
| Bitwise and shift | `&`, `\|`, `^`, `~`, `<<`, `>>`, `>>>` | Manipulate individual bits and shift bit patterns |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, `%=` | Store or update a variable's value (right-to-left) |
| Ternary | `cond ? expr1 : expr2` | Select one of two values inline from a condition |

Logical `&&` and `||` perform **short-circuit evaluation**, meaning the right-hand operand is skipped whenever the left-hand operand already determines the answer. This lets guards such as `scores != null && scores.length > 0` avoid a `NullPointerException`, unlike bitwise `&` and `|` on booleans, which always evaluate both sides.

When operators mix in one expression, unary operators (`++`, `--`, `!`) run first, followed by multiplicative (`*`, `/`, `%`), additive (`+`, `-`), relational, equality, logical `&&`, logical `||`, ternary `?:`, and finally assignment. Adding parentheses removes ambiguity and keeps code readable.

## Control statements

Control statements direct execution along branches or loops instead of strictly top to bottom. Java groups them into selection, iteration, and jump statements.

- **Selection (`if-else`, `switch`):** An `if-else` chain evaluates boolean conditions sequentially, while `switch` matches an integer, `char`, `String`, or `enum` expression against `case` labels.
- **Iteration (`while`, `do-while`, `for`, `for-each`):** A `while` loop tests its condition before entering, `do-while` runs its body at least once before testing, `for` combines initialization, condition, and update, and `for-each` (`for (int x : arr)`) visits every element without an index.
- **Jump (`break`, `continue`, `return`):** The `break` statement exits the innermost loop or `switch`, `continue` skips to the next loop iteration, and `return` exits the current method with an optional value.

## Arrays in Java

An **array** is a fixed-length object storing elements of a single type at contiguous zero-based indices. You create a one-dimensional array with `new int[size]` or a literal initializer `{10, 20, 30}`, and read its capacity from the `length` field.

Multidimensional arrays in Java are arrays of arrays, so rows in a 2D array `int[][] grid` can even have different lengths (ragged arrays). Traversing a 2D array uses an outer loop over `grid.length` and an inner loop over `grid[r].length`.

### Worked example: casting, short-circuiting, and 2D array summary

The program below computes row totals from a 2D marks table, safely divides using explicit `double` casting, guards against empty rows with short-circuit `&&`, and assigns a letter grade via `switch`.

```java title="GradeAnalyzer.java"
public class GradeAnalyzer {
    public static void main(String[] args) {
        int[][] marks = {
            {88, 92, 85},
            {70, 64, 72}
        };

        for (int r = 0; r < marks.length; r++) {
            int sum = 0;
            for (int score : marks[r]) {
                sum += score;
            }
            double avg = (marks[r] != null && marks[r].length > 0)
                ? (double) sum / marks[r].length
                : 0.0;
            int bucket = (int) avg / 10;
            char grade = switch (bucket) {
                case 9, 10 -> 'A';
                case 8 -> 'B';
                case 7 -> 'C';
                default -> 'D';
            };
            System.out.println("Student " + (r + 1) + ": avg=" + avg + ", grade=" + grade);
        }
    }
}
```

For student 1, `sum` is `265`, `(double) sum / 3` forces floating-point division to produce `88.333...`, and `(int) avg / 10` truncates to `8`, matching `case 8`.

```text title="Output"
Student 1: avg=88.33333333333333, grade=B
Student 2: avg=68.66666666666667, grade=D
```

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
