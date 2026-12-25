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
