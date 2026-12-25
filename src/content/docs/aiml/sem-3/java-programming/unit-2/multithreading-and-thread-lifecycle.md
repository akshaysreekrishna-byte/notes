---
title: "Java Thread Model and Creating Threads"
description: "How Java's multithreading model works, thread life cycle states, creating threads with Thread and Runnable, and coordinating them with join, isAlive, and priorities."
---

A single-threaded program executes one sequence of instructions at a time, so a slow task such as reading a file or waiting for network data stalls the entire application. Multithreading lets a Java program split independent tasks across concurrent execution paths inside the same process, keeping CPU cores busy and interfaces responsive.

:::note[Definition]
A **thread** is the smallest independent path of execution within a process. All threads of a Java process share the same heap memory and class metadata, while each thread maintains its own call stack and program counter.
:::

## The Java thread model and life cycle

Because threads share the process heap, switching between threads takes far less time and memory than switching between separate operating system processes. The JVM schedules threads preemptively or via time-slicing through the host operating system, transitioning each thread through well-defined states from creation to completion.

```mermaid
flowchart LR
    N["New"] -->|"start()"| R["Runnable"]
    R -->|"JVM scheduler"| X["Running"]
    X -->|"yield() / time slice"| R
    X -->|"sleep() / join() / lock wait"| W["Blocked / Waiting"]
    W -->|"Time expires / notified"| R
    X -->|"run() finishes"| T["Terminated"]
```

In Java's `Thread.State` enum, the ready-to-run and actively executing phases share the single `RUNNABLE` constant because the OS scheduler controls when a ready thread actually runs on a CPU core.

- **New:** a `Thread` object has been instantiated with `new`, but `start()` has not yet been called, so no OS thread or call stack exists.
- **Runnable:** `start()` has allocated a new call stack and registered the thread with the scheduler, making it eligible to run whenever a CPU core is available.
- **Running:** the thread scheduler has selected the thread from the runnable pool and is actively executing the statements inside its `run()` method.
- **Blocked, Waiting, or Timed Waiting:** the thread has paused execution because it is waiting for a monitor lock (`BLOCKED`), waiting indefinitely for another thread via `join()` (`WAITING`), or sleeping for a fixed duration via `sleep()` (`TIMED_WAITING`).
- **Terminated:** the `run()` method has returned normally or exited because of an uncaught exception, and the thread cannot be restarted.

When multiple threads modify shared objects simultaneously, coordination rules are required to prevent corrupted state; these mechanisms are covered in [Synchronization, Inter-Thread Communication, and Deadlock](../synchronization-communication-and-deadlock/).

## The main thread

When the JVM launches a program, it automatically creates one non-daemon thread called `main` to invoke `public static void main(String[] args)`. Calling the static method `Thread.currentThread()` returns a reference to whichever thread is executing that line, allowing you to inspect or rename it.

```java title="MainThreadDemo.java"
public class MainThreadDemo {
    public static void main(String[] args) {
        Thread current = Thread.currentThread();
        System.out.println("Default name: " + current.getName());
        System.out.println("Default priority: " + current.getPriority());

        current.setName("ControllerThread");
        current.setPriority(8);
        System.out.println("Updated name: " + current.getName());
        System.out.println("Updated priority: " + current.getPriority());
    }
}
```

```text title="Output"
Default name: main
Default priority: 5
Updated name: ControllerThread
Updated priority: 8
```

Every child thread spawned from `main` initially inherits the priority of the parent thread that created it.

## Extending Thread vs implementing Runnable

Java provides two standard ways to define the code a new thread will execute: subclassing `java.lang.Thread` and overriding `run()`, or implementing the `java.lang.Runnable` functional interface and passing that instance to a `Thread` constructor.

```java title="CounterThreadDemo.java"
class CounterThread extends Thread {
    @Override
    public void run() {
        System.out.println("Running in: " + Thread.currentThread().getName());
    }
}

public class CounterThreadDemo {
    public static void main(String[] args) {
        CounterThread worker = new CounterThread();
        worker.setName("Counter-1");
        worker.start();
    }
}
```

```text title="Output"
Running in: Counter-1
```

| Aspect | Extending Thread | Implementing Runnable |
|---|---|---|
| Class inheritance | Uses up single inheritance | Class can still extend another |
| Design separation | Mixes task with thread control | Separates task from thread runner |
| Task sharing | Each thread is a new object | Multiple threads share one target |
| Recommended use | Simple one-off thread classes | Production and pooled tasks |

Implementing `Runnable` is preferred in object-oriented design because Java permits a class to extend only one superclass. Separating the task (`Runnable`) from the execution mechanism (`Thread`) also lets multiple threads operate on a single shared task instance.

:::caution[Common mistake]
Calling `t.run()` directly instead of `t.start()`. Invoking `run()` executes the method synchronously on the caller's existing stack like an ordinary method call; only `start()` requests a new call stack from the JVM and launches concurrent execution.
:::

## Multiple threads, join, isAlive, and priorities

A single application often launches several worker threads and must wait for all of them to finish before combining their results. Java supplies status checks, synchronization joins, and priority constants for coordinating multiple threads.

| Member | Kind | Purpose |
|---|---|---|
| `MIN_PRIORITY` | Constant (`1`) | Lowest scheduling priority a thread can hold |
| `NORM_PRIORITY` | Constant (`5`) | Default priority assigned to `main` and new threads |
| `MAX_PRIORITY` | Constant (`10`) | Highest scheduling priority hint to the JVM |
| `setPriority(int)` | Instance method | Updates thread priority between `1` and `10` |
| `getPriority()` | Instance method | Returns the thread's current integer priority |
| `isAlive()` | Instance method | Returns `true` after `start()` until termination |
| `join()` | Instance method | Pauses the calling thread until target finishes |

Priority values are hints to the underlying OS scheduler rather than strict guarantees. Never rely on thread priorities for program correctness, because an operating system may still interleave lower-priority threads freely.

```java title="ParallelSumDemo.java"
class RangeSumTask implements Runnable {
    private final int start;
    private final int end;
    private int partialSum;

    RangeSumTask(int start, int end) {
        this.start = start;
        this.end = end;
    }

    @Override
    public void run() {
        try {
            Thread.sleep(50);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        int sum = 0;
        for (int i = start; i <= end; i++) {
            sum += i;
        }
        this.partialSum = sum;
    }

    int getPartialSum() {
        return partialSum;
    }
}

public class ParallelSumDemo {
    public static void main(String[] args) throws InterruptedException {
        RangeSumTask firstHalf = new RangeSumTask(1, 50);
        RangeSumTask secondHalf = new RangeSumTask(51, 100);

        Thread t1 = new Thread(firstHalf, "Worker-1");
        Thread t2 = new Thread(secondHalf, "Worker-2");
        t1.setPriority(Thread.MAX_PRIORITY);
        t2.setPriority(Thread.MIN_PRIORITY);

        t1.start();
        t2.start();
        System.out.println("Worker-1 alive during run: " + t1.isAlive());

        t1.join();
        t2.join();
        System.out.println("Worker-1 alive after join: " + t1.isAlive());
        int total = firstHalf.getPartialSum() + secondHalf.getPartialSum();
        System.out.println("Total sum (1..100): " + total);
    }
}
```

```text title="Output"
Worker-1 alive during run: true
Worker-1 alive after join: false
Total sum (1..100): 5050
```

Students commonly lose marks in exams by forgetting that `join()` throws the checked `InterruptedException` (requiring `throws` or `try-catch`), by calling `start()` twice on a terminated thread (which throws `IllegalThreadStateException`), or by stating that `Thread.State` has a separate `RUNNING` enum constant.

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
