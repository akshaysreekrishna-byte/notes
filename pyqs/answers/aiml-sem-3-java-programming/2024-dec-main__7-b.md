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
