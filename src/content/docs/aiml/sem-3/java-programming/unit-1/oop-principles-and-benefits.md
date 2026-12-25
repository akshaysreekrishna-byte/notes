---
title: "OOP Principles and Benefits"
description: "The four core principles of object-oriented programming in Java, how OOP differs from procedural programming, and the benefits of object-oriented design."
---

Software grows difficult to change when unrelated functions freely modify shared global variables. Object-Oriented Programming (OOP) addresses this by organizing a program around **objects**, which are self-contained units that bundle data (fields) and the operations on that data (methods). Instead of passing raw structures across independent procedures, objects interact by calling one another's methods.

:::note[Definition]
**Object-Oriented Programming (OOP)** is a programming paradigm that models software as interacting objects, each combining state and behavior behind a controlled interface built on encapsulation, abstraction, inheritance, and polymorphism.
:::

## Procedural vs. Object-Oriented Programming

Procedural languages such as C divide a program into functions that act on shared data structures. When a data format changes, every function reading or writing that structure must be inspected and updated. Object-oriented languages such as Java invert this structure by placing data inside classes and allowing access only through class methods, which limits the ripple effects of change.

| Aspect | Procedural programming | Object-oriented programming |
|---|---|---|
| Program unit | Functions and procedures | Classes and objects |
| Data security | Data is often global and exposed | Fields can be hidden with access control |
| Data and behavior | Kept separate in structs and functions | Bundled together inside one class |
| Code reuse | Reuses standalone functions | Reuses classes through composition and inheritance |
| Change impact | Data changes affect many functions | Internal changes stay isolated inside the class |

## The Four Core Principles of OOP

Every object-oriented system rests on four core principles: encapsulation, abstraction, inheritance, and polymorphism. Together, they control who can modify data, what details callers must know, how classes share logic, and how one common interface can trigger different behaviors.

### Encapsulation

**Encapsulation** wraps data fields and the methods that manipulate them into a single class while restricting direct external access to internal state. In Java, a class marks its fields `private` and provides `public` methods to read or update them, ensuring invalid values cannot bypass validation rules. See [Classes, Objects, Constructors, and Methods](../classes-objects-constructors-and-methods/) for full details on access modifiers and constructors.

```java title="BankAccountDemo.java"
class BankAccount {
    private double balance;

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public double getBalance() {
        return balance;
    }
}

public class BankAccountDemo {
    public static void main(String[] args) {
        BankAccount account = new BankAccount();
        account.deposit(1500.0);
        account.deposit(-200.0);
        System.out.println("Balance: " + account.getBalance());
    }
}
```

```text title="Output"
Balance: 1500.0
```

Because `balance` is `private`, external code cannot write `account.balance = -200.0`. Every update passes through `deposit()`, which ignores the negative amount and preserves a valid account state.

### Abstraction

**Abstraction** shows only the essential operations an object supports while hiding the internal steps required to perform them. A caller invokes a method by name and parameters without needing to know how data is stored, validated, or logged internally.

In `BankAccountDemo`, `main()` calls `account.deposit(1500.0)` and `account.getBalance()` without knowing whether the balance is stored as a `double`, computed from a transaction list, or backed by a database. Java formalizes abstraction at scale using abstract classes in [Polymorphism, Method Overriding, and Abstract Classes](../polymorphism-and-abstract-classes/) and contracts in [Interfaces in Java](../../unit-2/interfaces-in-java/).

### Inheritance

**Inheritance** allows a new class (the subclass) to acquire the fields and methods of an existing class (the superclass) so common behavior is written once and extended with specialized features. For full Java syntax, constructor order, and the `super` keyword, see [Inheritance and the super Keyword](../inheritance-and-super/).

```java title="AccountInheritanceDemo.java"
class BaseAccount {
    private double balance;

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public double getBalance() {
        return balance;
    }
}

class SavingsAccount extends BaseAccount {
    private double interestRate = 0.05;

    public void applyInterest() {
        deposit(getBalance() * interestRate);
    }
}

public class AccountInheritanceDemo {
    public static void main(String[] args) {
        SavingsAccount savings = new SavingsAccount();
        savings.deposit(2000.0);
        savings.applyInterest();
        System.out.println("After interest: " + savings.getBalance());
    }
}
```

```text title="Output"
After interest: 2100.0
```

Here `SavingsAccount` reuses `deposit()` and `getBalance()` from `BaseAccount` and adds `applyInterest()` without duplicating balance storage or validation logic.

### Polymorphism

**Polymorphism** means "many forms" and lets one parent reference or method call operate on objects of different subclasses, where each object executes its own version of the behavior. For method overriding rules and dynamic method dispatch, see [Polymorphism, Method Overriding, and Abstract Classes](../polymorphism-and-abstract-classes/).

```java title="NotificationDemo.java"
class Notification {
    public void send(String message) {
        System.out.println("General notice: " + message);
    }
}

class EmailNotification extends Notification {
    @Override
    public void send(String message) {
        System.out.println("Email sent: " + message);
    }
}

class SmsNotification extends Notification {
    @Override
    public void send(String message) {
        System.out.println("SMS sent: " + message);
    }
}

public class NotificationDemo {
    public static void main(String[] args) {
        Notification[] alerts = { new EmailNotification(), new SmsNotification() };
        for (Notification alert : alerts) {
            alert.send("Exam schedule updated");
        }
    }
}
```

```text title="Output"
Email sent: Exam schedule updated
SMS sent: Exam schedule updated
```

The loop in `main()` treats every element as a `Notification`, yet Java invokes `EmailNotification.send()` for the first object and `SmsNotification.send()` for the second.

## Benefits of Object-Oriented Development

Applying these four principles produces codebases that remain manageable as requirements and team sizes grow. Each benefit traces directly back to isolating state and programming against shared contracts.

- **Modularity:** Each class owns a focused responsibility, so developers can build, test, and debug individual components independently.
- **Reusability:** Existing classes and parent hierarchies can be reused across multiple modules or projects without rewriting core logic.
- **Maintainability:** Because internal fields and algorithms stay hidden behind public methods, fixing a bug inside one class rarely breaks callers elsewhere.
- **Extensibility:** New features can be introduced by adding new subclasses that fit existing parent contracts rather than editing stable existing code.
- **Data security:** Access modifiers block arbitrary external writes to fields, forcing all state changes through validated class methods.

:::caution[Common mistake]
Treating **encapsulation** and **abstraction** as identical terms. Encapsulation is the mechanism of bundling fields and methods together while restricting direct access to state, whereas abstraction is the design practice of exposing only essential operations and hiding implementation complexity.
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
