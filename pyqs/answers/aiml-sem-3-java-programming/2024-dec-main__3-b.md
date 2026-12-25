The `java.io.PrintWriter` class writes human-readable character data to a destination file using convenient methods such as `print()`, `println()`, and `printf()`. When the text to be stored is already defined inside the program as strings, arrays, or variables, `PrintWriter` wrapped around a `BufferedWriter` and `FileWriter` saves that internal data directly to disk with minimal overhead.

```java
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;

public class SaveInternalContent {
    public static void main(String[] args) {
        String title = "Java Unit 3 Summary";
        String[] lines = {
            "1. PrintWriter formats text for character output.",
            "2. BufferedWriter reduces disk write calls.",
            "3. try-with-resources closes streams automatically."
        };
        int totalTopics = lines.length;

        try (PrintWriter writer = new PrintWriter(
                new BufferedWriter(new FileWriter("summary.txt")))) {

            writer.println(title);
            writer.println("-------------------");

            for (String line : lines) {
                writer.println(line);
            }

            writer.print("Total topics saved: ");
            writer.printf("%d%n", totalTopics);

            if (writer.checkError()) {
                System.out.println("Write failed while saving content.");
            } else {
                System.out.println("Content saved to summary.txt successfully.");
            }
        } catch (IOException e) {
            System.out.println("Unable to open file: " + e.getMessage());
        }
    }
}
```

**Defining in-program content.** Inside `main()`, `title`, the `String[]` array `lines`, and `totalTopics` hold all data directly in memory without reading from the keyboard or another file.

**Opening the layered stream.** `FileWriter("summary.txt")` connects to the target file (creating or overwriting it), `BufferedWriter` batches character writes in an 8192-character memory buffer, and `PrintWriter` provides formatted text methods. Declaring `writer` in `try-with-resources` guarantees automatic flushing and closing when execution leaves the `try` block.

**Writing and verifying output.** First, `writer.println(title)` and a separator line are written, each ending with a newline. Next, the enhanced `for` loop writes every element of `lines` on its own line. Then `writer.print(...)` writes the label without a newline, and `writer.printf("%d%n", totalTopics)` appends the integer count and a line break. Finally, `writer.checkError()` verifies that no write failure occurred, because `PrintWriter` suppresses `IOException` inside its write methods while `catch (IOException e)` handles failures when opening or closing the file.

**Resulting file trace.** Running the program creates `summary.txt` containing:

```text
Java Unit 3 Summary
-------------------
1. PrintWriter formats text for character output.
2. BufferedWriter reduces disk write calls.
3. try-with-resources closes streams automatically.
Total topics saved: 3
```
