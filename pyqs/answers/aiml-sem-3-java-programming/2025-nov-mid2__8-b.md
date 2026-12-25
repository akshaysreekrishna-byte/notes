To copy any text or binary file safely without altering raw bytes, the program reads the source and destination file names with `Scanner` and transfers data using `FileInputStream` and `FileOutputStream` wrapped in buffered streams.

```java
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.util.Scanner;

public class FileCopyDemo {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter source file name: ");
        String sourcePath = sc.nextLine();
        System.out.print("Enter destination file name: ");
        String destPath = sc.nextLine();

        try (BufferedInputStream in = new BufferedInputStream(new FileInputStream(sourcePath));
             BufferedOutputStream out = new BufferedOutputStream(new FileOutputStream(destPath))) {
            int byteRead;
            while ((byteRead = in.read()) != -1) {
                out.write(byteRead);
            }
            System.out.println("File copied successfully.");
        } catch (IOException e) {
            System.out.println("Error copying file: " + e.getMessage());
        }
    }
}
```

**Line-by-line explanation:**

- **Input paths:** `Scanner(System.in)` reads `sourcePath` and `destPath` using `nextLine()` so file paths with spaces work properly.
- **Stream setup (`try-with-resources`):** `FileInputStream` opens the source file and `FileOutputStream` creates or overwrites the destination file. Wrapping them in `BufferedInputStream` and `BufferedOutputStream` buffers bytes in memory (8 KB by default) to reduce operating-system calls, and `try-with-resources` closes both streams automatically when the block finishes.
- **Copy loop:** `in.read()` returns the next byte as an `int` (`0` to `255`) or `-1` at end-of-file. Storing the result in `int byteRead` instead of `byte` prevents a valid `0xFF` byte from looking like `-1`. Each read byte is passed to `out.write(byteRead)`.
- **Trace and error handling:** For a source file containing `"Hi"`, the loop reads `72`, writes `72`, reads `105`, writes `105`, then receives `-1` and exits, printing `"File copied successfully."`. Any missing file or permission failure is caught by `IOException`.
