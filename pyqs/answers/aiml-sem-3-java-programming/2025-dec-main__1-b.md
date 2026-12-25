The **`throws`** keyword is used in a method signature to declare checked exceptions that the method does not catch locally and instead propagates up the call stack to its caller. Because the Java compiler (`javac`) requires every checked exception—such as `IOException` or `ClassNotFoundException`—to be either caught or declared, `throws` informs callers that they must handle or re-declare those exceptions.

```java
static int dividePositive(int a, int b) throws IOException {
    if (a == 999) {
        throw new IOException("Simulated I/O log failure");
    }
    return a / b;
}
```

Unlike `throw`, which explicitly raises a single exception object inside a method body, `throws` lists exception types in the method header.
