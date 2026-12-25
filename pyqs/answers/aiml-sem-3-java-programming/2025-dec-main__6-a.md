Both `FileReader` and `BufferedReader` belong to `java.io` and inherit from `Reader` to handle 16-bit Unicode text, but they serve distinct roles in an input pipeline.

**Difference between `BufferedReader` and `FileReader`.**

| Feature | `FileReader` | `BufferedReader` |
|---|---|---|
| Role | Source stream that connects directly to a text file | Wrapper stream that adds buffering to any `Reader` |
| Buffer support | No internal character buffer; decodes on small reads | Uses an internal 8192-character buffer by default |
| Line reading | Reads a single `int` character or `char[]` array | Provides `readLine()` to return a whole `String` |
| Performance | Frequent underlying decoding calls for small reads | Refills the buffer in bulk, reducing I/O overhead |
| Chaining | Wraps a file path or `File` object directly | Wraps another `Reader` such as `FileReader` |

Use `FileReader` directly only when reading raw characters into a large custom array, and wrap it inside `BufferedReader` whenever reading line-oriented text or iterating through large files.

**Program to count lines using `BufferedReader`.**

```java
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class LineCounter {
    public static void main(String[] args) {
        int lineCount = 0;

        try (BufferedReader reader = new BufferedReader(new FileReader("notes.txt"))) {
            while (reader.readLine() != null) {
                lineCount++;
            }
            System.out.println("Total number of lines: " + lineCount);
        } catch (IOException e) {
            System.out.println("Error reading file: " + e.getMessage());
        }
    }
}
```

**Explanation.** First, `new FileReader("notes.txt")` opens the character stream from disk, and `BufferedReader` wraps it to buffer incoming characters in memory. Declaring `reader` inside a `try-with-resources` block ensures Java invokes `close()` automatically even if an `IOException` occurs. Inside the `while` loop, `reader.readLine()` reads one line of text per iteration without trailing newline characters and returns `null` when the end of the file is reached. Each non-null line increments `lineCount`. After the loop exits, the program prints the total line count.
