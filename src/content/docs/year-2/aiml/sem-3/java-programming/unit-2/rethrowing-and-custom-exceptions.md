---
title: "Rethrowing Exceptions and Custom Exception Subclasses"
description: "How to rethrow exceptions with causal chaining and define checked or unchecked custom exception classes in Java."
---

While [Exception Handling Fundamentals](../exception-handling-fundamentals/) covers `try-catch-finally` blocks and built-in exceptions, applications often need finer control over how errors propagate. A `catch` block may perform local cleanup and rethrow a failure to its caller, or raise a domain-specific exception such as `InsufficientFundsException` instead of a generic error.

## Rethrowing and exception chaining

When a method cannot recover completely from an error, it catches the exception, logs context or releases resources, and rethrows it using `throw`. When translating a low-level error into a higher-level abstraction, **exception chaining** links the original exception as the cause so `getCause()` and stack traces preserve the root failure.

- **Direct rethrow (`throw e;`):** forwards the caught exception object directly to the caller while keeping its original type and stack trace.
- **Constructor chaining (`super(message, cause)`):** attaches the original `Throwable` inside a wrapper exception when crossing architectural layers.
- **Deferred chaining (`initCause(cause)`):** sets the underlying cause after construction when an exception class lacks a two-argument cause constructor.

## Custom exception subclasses

Java lets you define domain-specific error types by subclassing existing exception classes. Extend `Exception` to create a **checked exception** that callers must catch or declare with `throws`, or extend `RuntimeException` for an **unchecked exception** representing programming or contract errors. Provide constructors that forward `super(message)` and `super(message, cause)`.

```java title="BankDemo.java"
class InsufficientFundsException extends Exception {
    public InsufficientFundsException(String message) {
        super(message);
    }

    public InsufficientFundsException(String message, Throwable cause) {
        super(message, cause);
    }
}

class PaymentFailedException extends Exception {
    public PaymentFailedException(String message) {
        super(message);
    }
}

class BankAccount {
    private double balance;

    public BankAccount(double balance) {
        this.balance = balance;
    }

    public void withdraw(double amount) throws InsufficientFundsException {
        if (amount > balance) {
            throw new InsufficientFundsException(
                "Shortfall of " + (amount - balance) + " for withdrawal of " + amount
            );
        }
        balance -= amount;
    }
}

public class BankDemo {
    static void processTransfer(BankAccount account, double amount) throws PaymentFailedException {
        try {
            account.withdraw(amount);
        } catch (InsufficientFundsException e) {
            System.out.println("Logging failure: " + e.getMessage());
            PaymentFailedException wrapped = new PaymentFailedException("Transfer rejected");
            wrapped.initCause(e);
            throw wrapped;
        }
    }

    public static void main(String[] args) {
        BankAccount account = new BankAccount(500.0);
        try {
            processTransfer(account, 800.0);
        } catch (PaymentFailedException e) {
            System.out.println("Error: " + e.getMessage());
            System.out.println("Cause: " + e.getCause().getMessage());
        }
    }
}
```

```text title="Output"
Logging failure: Shortfall of 300.0 for withdrawal of 800.0
Error: Transfer rejected
Cause: Shortfall of 300.0 for withdrawal of 800.0
```

:::caution[Common mistake]
Throwing a new exception from a `catch` block without passing the original `Throwable` discards the root stack trace and hides why the operation failed. Also avoid extending `Throwable` or `Error` directly; always subclass `Exception` or `RuntimeException`.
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
