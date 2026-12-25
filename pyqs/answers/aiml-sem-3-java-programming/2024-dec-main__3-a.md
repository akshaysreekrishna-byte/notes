Java classifies exceptions into **checked** and **unchecked** categories based on whether the compiler (`javac`) forces the program to handle them before compilation succeeds. Both inherit from `java.lang.Throwable`, with `Exception` representing recoverable application conditions and `Error` representing serious JVM failures.

**Checked Exceptions.** Any direct or indirect subclass of `java.lang.Exception` other than `RuntimeException` is a checked exception. The compiler verifies at compile time that code capable of throwing a checked exception either handles it inside a `try-catch` block or declares it in the method signature using `throws`. Checked exceptions model external failures outside the program's direct control, such as a missing file (`IOException`) or a missing dynamically loaded class (`ClassNotFoundException`).

```java
import java.io.FileReader;
import java.io.IOException;

public class CheckedExample {
    public static void main(String[] args) {
        try (FileReader reader = new FileReader("data.txt")) {
            System.out.println("Opened file, first char code: " + reader.read());
        } catch (IOException e) {
            System.out.println("Checked exception handled: " + e.getMessage());
        }
    }
}
```

**Unchecked Exceptions.** Subclasses of `java.lang.RuntimeException` (and `java.lang.Error`) are unchecked exceptions. The compiler does not require `try-catch` or `throws` declarations for them because they usually stem from programming logic defects that should be fixed rather than caught everywhere, such as dividing by zero (`ArithmeticException`), dereferencing `null` (`NullPointerException`), or parsing invalid text (`NumberFormatException`).

```java
public class UncheckedExample {
    public static void main(String[] args) {
        int numerator = 10, denominator = 0;
        // Compiles without try-catch; throws ArithmeticException at run time
        System.out.println(numerator / denominator);
    }
}
```

**Key Differences.**

| Feature | Checked Exception | Unchecked Exception |
|---|---|---|
| Base class | `Exception` (excluding `RuntimeException`) | `RuntimeException` or `Error` |
| Compile-time rule | Must be caught or declared with `throws` | No `try-catch` or `throws` required |
| Typical cause | External failures (files, streams, missing classes) | Logic bugs (bad index, `null` reference, zero divisor) |
| Common examples | `IOException`, `ClassNotFoundException` | `ArithmeticException`, `NullPointerException` |

**When to use which.** Use checked exceptions when a caller can reasonably recover from an external failure, and reserve unchecked exceptions for violated preconditions or programming bugs.
