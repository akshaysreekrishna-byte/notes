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
