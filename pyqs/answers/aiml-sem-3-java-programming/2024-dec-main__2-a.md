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
