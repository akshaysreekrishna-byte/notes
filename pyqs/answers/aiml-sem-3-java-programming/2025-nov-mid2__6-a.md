`DataOutputStream` and `DataInputStream` in `java.io` are byte-stream wrappers that write and read Java primitive types and UTF strings in platform-independent big-endian binary format. Unlike text writers such as `PrintWriter`, they store raw binary representations so numeric values keep their exact precision without text conversion.

```java
import java.io.BufferedInputStream;
import java.io.BufferedOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;

public class DataStreamDemo {
    public static void main(String[] args) {
        String fileName = "student.dat";

        // Writing various data types to the binary file
        try (DataOutputStream out = new DataOutputStream(
                new BufferedOutputStream(new FileOutputStream(fileName)))) {
            out.writeInt(101);
            out.writeDouble(8.75);
            out.writeBoolean(true);
            out.writeChar('A');
            out.writeUTF("Asha");
        } catch (IOException e) {
            System.out.println("Write error: " + e.getMessage());
        }

        // Reading back in the exact same type order
        try (DataInputStream in = new DataInputStream(
                new BufferedInputStream(new FileInputStream(fileName)))) {
            int roll = in.readInt();
            double gpa = in.readDouble();
            boolean passed = in.readBoolean();
            char grade = in.readChar();
            String name = in.readUTF();

            System.out.println("Roll: " + roll + ", Name: " + name);
            System.out.println("GPA: " + gpa + ", Grade: " + grade + ", Passed: " + passed);
        } catch (IOException e) {
            System.out.println("Read error: " + e.getMessage());
        }
    }
}
```

```text
Roll: 101, Name: Asha
GPA: 8.75, Grade: A, Passed: true
```

**How the program works.**

1. **Stream layering:** `FileOutputStream` and `FileInputStream` connect directly to `student.dat` on disk. Wrapping them with `BufferedOutputStream` and `BufferedInputStream` adds an 8 KB in-memory buffer that reduces operating-system calls, while `DataOutputStream` and `DataInputStream` provide typed primitive and string methods on top.
2. **Writing binary data:** Inside the first `try` block, `writeInt()`, `writeDouble()`, `writeBoolean()`, `writeChar()`, and `writeUTF()` encode each argument into big-endian bytes (for instance, 4 bytes for `int`, 8 bytes for `double`, and length-prefixed UTF-8 for `String`).
3. **Matching read sequence:** Because a binary file stores raw bytes with no field names or type tags, `DataInputStream` must call `readInt()`, `readDouble()`, `readBoolean()`, `readChar()`, and `readUTF()` in the exact same order to reconstruct each value accurately. Reading a file written by `DataOutputStream` with a character stream like `BufferedReader` produces garbled output.
4. **Automatic closing:** Both wrapper streams implement `Closeable` (which extends `AutoCloseable`), so `try-with-resources` closes the output stream before reading begins and releases all file descriptors cleanly even if an `IOException` occurs.
