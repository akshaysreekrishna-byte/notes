---
title: "PYQs: Unit 3: Collections Framework, Utility Classes, and Java I/O"
---

Questions are grouped by marks. Click a question to see its answer.

## Frequently asked

<details>
<summary>

**Q4(b)** · <span class="pyq-badge medium">6 marks</span> · <span class="pyq-badge hot">Asked 2 times</span> Dec 2024 / Jan 2025, Main (CSE), Dec 2024 / Jan 2025, Main (CSE)

Write down the interface hierarchy of the Collection interface using a neat sketch. Write down all of the concrete class implementations available in the hierarchy with their salient characteristics.

</summary>

**Interface hierarchy.** Every standard single-element container in `java.util` descends from `Iterable` and `Collection`, separating behavior contracts from storage implementations. Key-value `Map` types sit in a separate hierarchy and do not extend `Collection`.

```mermaid
flowchart TD
    I["Iterable"] --> C["Collection"]
    C --> L["List"]
    C --> S["Set"]
    S --> SS["SortedSet"]
    SS --> NS["NavigableSet"]
    C --> Q["Queue"]
    Q --> D["Deque"]
```

- **`Iterable`:** root interface exposing `iterator()` to support enhanced `for-each` traversal.
- **`Collection`:** base contract for element groups defining `add()`, `remove()`, `size()`, and `clear()`.
- **`List`:** ordered, index-based sequence permitting duplicate elements and positional access.
- **`Set`, `SortedSet`, and `NavigableSet`:** enforce unique elements; `SortedSet` adds ascending order and `NavigableSet` adds closest-match lookup methods.
- **`Queue` and `Deque`:** represent waiting lines, supporting FIFO processing in `Queue` and double-ended operations in `Deque`.

**Concrete class implementations.**

| Class | Interface(s) | Salient characteristics |
|---|---|---|
| `ArrayList` | `List` | Resizable array growing by 50%; unsynchronized; $O(1)$ random access `get(i)`; $O(n)$ middle shifts; allows `null` |
| `LinkedList` | `List`, `Deque` | Doubly linked node chain; unsynchronized; $O(1)$ head/tail insertion; $O(n)$ indexed access; allows `null` |
| `Vector` | `List` | Legacy synchronized resizable array; doubles capacity by default; supports `Enumeration` and `Iterator` |
| `Stack` | `List` (extends `Vector`) | Legacy synchronized LIFO container adding `push()`, `pop()`, and `peek()` |
| `HashSet` | `Set` | Backed by a `HashMap` hash table; unordered; $O(1)$ average lookup; permits one `null` |
| `LinkedHashSet` | `Set` | Hash table paired with a doubly linked list; preserves insertion order; $O(1)$ average lookup |
| `TreeSet` | `NavigableSet` | Backed by a `TreeMap` Red-Black tree; sorted ascending order; $O(\log n)$ operations; rejects `null` |
| `PriorityQueue` | `Queue` | Binary heap ordering elements by natural order or `Comparator`; $O(\log n)$ insertion/removal; rejects `null` |
| `ArrayDeque` | `Deque` | Resizable circular array; faster than `Stack` and `LinkedList` for uncontended stacks/queues; rejects `null` |

</details>

## Medium answer (4 to 7 marks)

<details>
<summary>

**Q3(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Develop a program using PrintWriter to write employee records with employee_id, employee_name and salary into a text file.

</summary>

The `java.io.PrintWriter` class is a character-oriented output stream that writes formatted text representations of primitive values and strings using `print()`, `println()`, and `printf()`. Wrapping a `FileWriter` inside a `BufferedWriter` and `PrintWriter` buffers character writes in memory before flushing them to disk, making it well suited for writing structured text records such as employee details.

```java
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Scanner;

public class EmployeeRecordWriter {
    public static void main(String[] args) {
        try (Scanner sc = new Scanner(System.in);
             PrintWriter writer = new PrintWriter(
                     new BufferedWriter(new FileWriter("employees.txt")))) {

            System.out.print("Enter number of employees: ");
            int count = sc.nextInt();
            writer.println("employee_id\temployee_name\tsalary");

            for (int i = 1; i <= count; i++) {
                System.out.print("Enter employee_id: ");
                int employeeId = sc.nextInt();
                sc.nextLine(); // consume trailing newline

                System.out.print("Enter employee_name: ");
                String employeeName = sc.nextLine();

                System.out.print("Enter salary: ");
                double salary = sc.nextDouble();

                writer.printf("%d\t%s\t%.2f%n", employeeId, employeeName, salary);
            }

            if (writer.checkError()) {
                System.out.println("An error occurred while writing the file.");
            } else {
                System.out.println("Employee records saved to employees.txt.");
            }
        } catch (IOException e) {
            System.out.println("File error: " + e.getMessage());
        }
    }
}
```

**Stream setup and resource cleanup.** The `try-with-resources` header opens both `Scanner` for keyboard input and `PrintWriter` layered over `BufferedWriter` and `FileWriter("employees.txt")`. Because both classes implement `AutoCloseable`, Java automatically flushes buffered characters and closes the file when the block exits.

**Reading input fields safely.** Inside the `for` loop, `sc.nextInt()` reads `employee_id`. Because `nextInt()` leaves the trailing newline character in the input buffer, a dummy `sc.nextLine()` consumes that newline before the next `sc.nextLine()` reads the full `employee_name` (including spaces). Finally, `sc.nextDouble()` reads `salary`.

**Writing formatted records and checking errors.** `writer.println(...)` writes a tab-separated header row, and `writer.printf("%d\t%s\t%.2f%n", ...)` writes each employee record with `salary` formatted to two decimal places and a platform-independent line break (`%n`). Unlike `FileWriter`, `PrintWriter` methods do not throw `IOException` during writing, so `writer.checkError()` checks the internal error flag while the `catch` block handles file-opening errors.

**Execution trace.** If the user enters `2` followed by `(101, "Asha Rao", 55000.5)` and `(102, "Ravi Kiran", 62000)`, `employees.txt` receives three tab-separated lines:

```text
employee_id	employee_name	salary
101	Asha Rao	55000.50
102	Ravi Kiran	62000.00
```

</details>

<details>
<summary>

**Q4(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is a BitSet? Explain with an appropriate example where using BitSet is more efficient than using a boolean array.

</summary>

**What BitSet is.** A `java.util.BitSet` is a growable vector of bit flags indexed by non-negative integers (`0, 1, 2, ...`). Every bit represents a boolean state (`true` when set to `1`, `false` when cleared to `0`), and all bits start as `false` by default. Unlike fixed-size arrays, a `BitSet` expands automatically whenever a higher index is set.

**Why BitSet is more efficient than a boolean array.** In the JVM, a `boolean[]` typically uses one full byte (8 bits) per element so each flag is directly addressable in memory. In contrast, `BitSet` packs 64 flags into each internal 64-bit `long` word (`long[]`). For dense flag sets, `BitSet` therefore uses roughly one-eighth the memory of a `boolean[]`: storing 64,000 flags needs about 64,000 bytes in a `boolean[]`, compared with only 1,000 `long` words (8,000 bytes) in a `BitSet`. In addition, bitwise operations such as intersection (`and`), union (`or`), and symmetric difference (`xor`) process 64 flags per CPU word operation instead of iterating one element at a time.

**How BitSet works.** Programs create a `BitSet` with `new BitSet()` or `new BitSet(int nbits)` and manipulate bits through `set(int index)`, `clear(int index)`, and `get(int index)`. Bulk set methods such as `and(BitSet other)`, `or(BitSet other)`, and `xor(BitSet other)` mutate the target `BitSet` in place.

**Example: tracking lab attendance across 10,000 students.** Suppose a college records which students out of 10,000 attended Lab A and Lab B, and wants to find students who attended both labs.

```java
import java.util.BitSet;

public class AttendanceBitSetDemo {
    public static void main(String[] args) {
        BitSet labA = new BitSet(10000);
        BitSet labB = new BitSet(10000);

        labA.set(101); labA.set(205); labA.set(9999);
        labB.set(205); labB.set(450); labB.set(9999);

        BitSet bothLabs = (BitSet) labA.clone();
        bothLabs.and(labB); // intersects 64 flags per CPU word

        System.out.println("Attended both: " + bothLabs);
        System.out.println("Student 205 attended both? " + bothLabs.get(205));
    }
}
```

With two `boolean[10000]` arrays, storing the flags requires about 20,000 bytes and finding `bothLabs` requires a 10,000-step `for` loop. With `BitSet`, each set occupies only about 1,256 bytes (157 `long` words) and `bothLabs.and(labB)` computes the entire intersection in 157 word-level bitwise AND operations.

**Conclusion.** `BitSet` outperforms `boolean[]` whenever a program stores thousands of dense boolean flags or performs frequent bulk set intersections and unions.

</details>

<details>
<summary>

**Q4(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Differentiate between StringTokenizer and split() method. When would you prefer one over the other? Write a program to read a sentence from the user and split it in to words.

</summary>

**Comparison.** Both `StringTokenizer` and `String.split()` break text into substrings, but they differ in delimiter matching, return type, and handling of empty fields.

| Feature | `StringTokenizer` | `String.split()` |
|---|---|---|
| Package and kind | Legacy class in `java.util` | Instance method in `java.lang.String` |
| Delimiter rule | Set of independent single characters | Regular expression pattern |
| Empty tokens | Skips consecutive delimiters | Preserves empty strings `""` between delimiters |
| Return style | Sequential cursor (`hasMoreTokens()`, `nextToken()`) | Allocates and returns a `String[]` array |
| Returning delimiters | Optional via `returnDelims` flag | Discards matched delimiters |
| Recommended usage | Maintained for legacy compatibility | Preferred in modern Java applications |

**When to prefer one over the other.** Prefer `String.split()` in new code whenever you need regular-expression delimiters such as `"\\s+"` for multiple spaces, indexed random access through a `String[]` array, or preservation of empty fields between consecutive separators. Prefer `StringTokenizer` when maintaining older Java code, tokenizing strictly on fixed single-character delimiters without regex compilation overhead, or when delimiters themselves must be returned as tokens.

**Program to read and split a sentence.**

```java
import java.util.Scanner;

public class SentenceSplitter {
    public static void main(String[] args) {
        try (Scanner sc = new Scanner(System.in)) {
            System.out.print("Enter a sentence: ");
            String sentence = sc.nextLine().trim();

            if (sentence.isEmpty()) {
                System.out.println("No words entered.");
                return;
            }

            String[] words = sentence.split("\\s+");
            System.out.println("Words in the sentence:");
            for (String word : words) {
                System.out.println(word);
            }
        }
    }
}
```

**How the program works.** The `try`-with-resources block creates a `Scanner` attached to `System.in` and closes it automatically when finished. Calling `sc.nextLine()` reads the entire input line, and `trim()` removes leading or trailing spaces. The `isEmpty()` guard exits cleanly if the user submits a blank line. Otherwise, `split("\\s+")` splits on one or more whitespace characters so multiple spaces never create empty elements, and the enhanced `for` loop prints each word.

</details>

<details>
<summary>

**Q6(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between BufferedReader and FileReader? Write a program that uses BufferedReader to count the number of lines in a file.

</summary>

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

</details>

<details>
<summary>

**Q6(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to implement custom serialization by overriding writeObject() and readObject() methods.

</summary>

**Concept.** Default serialization saves every non-`transient`, non-`static` field directly, while `transient` fields are skipped and restored as `null` or `0`. When sensitive fields like passwords or PINs must be masked before storage and restored on load, a `Serializable` class implements custom serialization by defining two `private` callback methods: `writeObject(ObjectOutputStream out)` and `readObject(ObjectInputStream in)`. Although often described as overriding, these methods are `private` callbacks detected and invoked via reflection by the serialization streams rather than public methods from `Serializable`.

**Program for custom serialization using `writeObject()` and `readObject()`.**

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;

class UserAccount implements Serializable {
    private static final long serialVersionUID = 1L;
    private String username;
    private transient String password;

    public UserAccount(String username, String password) {
        this.username = username;
        this.password = password;
    }

    private void writeObject(ObjectOutputStream out) throws IOException {
        out.defaultWriteObject();
        String masked = "ENC:" + new StringBuilder(password).reverse();
        out.writeUTF(masked);
    }

    private void readObject(ObjectInputStream in) throws IOException, ClassNotFoundException {
        in.defaultReadObject();
        String stored = in.readUTF();
        String payload = stored.replaceFirst("^ENC:", "");
        this.password = new StringBuilder(payload).reverse().toString();
    }

    @Override
    public String toString() {
        return "UserAccount{username='" + username + "', password='" + password + "'}";
    }
}

public class CustomSerializationDemo {
    public static void main(String[] args) {
        UserAccount account = new UserAccount("ananya", "java2026");

        try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("account.ser"))) {
            out.writeObject(account);
            System.out.println("Serialized successfully.");
        } catch (IOException e) {
            e.printStackTrace();
        }

        try (ObjectInputStream in = new ObjectInputStream(new FileInputStream("account.ser"))) {
            UserAccount restored = (UserAccount) in.readObject();
            System.out.println("Restored: " + restored);
        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

**Trace and explanation.** In `UserAccount`, `password` is marked `transient` so Java's default reflection-based mechanism skips it and does not write the plain-text password to disk. When `out.writeObject(account)` runs in `main()`, `ObjectOutputStream` detects the `private` `writeObject()` method via reflection and invokes it automatically. Calling `out.defaultWriteObject()` first serializes all non-`transient` fields such as `username` using the standard stream protocol. Next, `writeObject()` reverses the password, prepends `"ENC:"`, and appends the masked string to the stream with `out.writeUTF()`.

During deserialization, `in.readObject()` skips `UserAccount`'s constructor, allocates memory, and invokes the `private` `readObject()` callback. Calling `in.defaultReadObject()` first populates `username` from the stream. Then `in.readUTF()` reads the custom string in the exact order it was written, strips the `"ENC:"` prefix, and reverses the characters back to `"java2026"`. Matching the write and read sequence strictly prevents stream corruption or `EOFException`. Thus, custom serialization protects sensitive `transient` fields or validates object invariants while keeping the automatic handling of regular `Serializable` fields intact.

</details>

<details>
<summary>

**Q6(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Write a program that demonstrates Data Output Stream and Data Input Stream which writes and then reads back various types of data to and from a file.

</summary>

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

</details>

<details>
<summary>

**Q6(b)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Explain about comparator and comparable and also mention the snippet to sort accounts by last name using comparator.

</summary>

Objects in a Java collection cannot be sorted with `Collections.sort()` or `list.sort()` unless Java knows how to compare two instances. The framework provides two interfaces for ordering: `Comparable` for natural order and `Comparator` for custom order.

**1. `Comparable<T>` (Natural Ordering).** Located in `java.lang`, `Comparable` is implemented by the class itself, which overrides `compareTo(T other)`. It returns a negative integer, zero, or a positive integer when `this` is less than, equal to, or greater than `other`. It defines one default sort order for the class.

**2. `Comparator<T>` (Custom Ordering).** Located in `java.util`, `Comparator` is implemented externally (as a separate class, anonymous class, or lambda) by overriding `compare(T a, T b)`. It supports multiple sort orders without modifying the target class and is preferred when sorting by different attributes such as last name or balance.

| Feature | `Comparable<T>` | `Comparator<T>` |
|---|---|---|
| Package | `java.lang` | `java.util` |
| Method | `compareTo(T other)` | `compare(T a, T b)` |
| Sort sequences | Single natural order | Multiple custom orders |
| Target class change | Class must implement it | Target class stays unchanged |

**Snippet to sort `Account` objects by last name using `Comparator`.**

```java
import java.util.*;

class Account {
    int accountNo;
    String firstName;
    String lastName;

    Account(int accountNo, String firstName, String lastName) {
        this.accountNo = accountNo;
        this.firstName = firstName;
        this.lastName = lastName;
    }

    @Override
    public String toString() {
        return accountNo + ": " + firstName + " " + lastName;
    }
}

public class AccountSortDemo {
    public static void main(String[] args) {
        List<Account> accounts = new ArrayList<>(List.of(
            new Account(102, "Asha", "Verma"),
            new Account(101, "Kiran", "Rao"),
            new Account(103, "Meera", "Nair")
        ));

        Comparator<Account> byLastName = new Comparator<Account>() {
            @Override
            public int compare(Account a, Account b) {
                return a.lastName.compareToIgnoreCase(b.lastName);
            }
        };

        Collections.sort(accounts, byLastName);
        System.out.println(accounts);
    }
}
```

In this snippet, `byLastName` overrides `compare(Account a, Account b)` using `String.compareToIgnoreCase()`, sorting the list alphabetically by `lastName`.

</details>

<details>
<summary>

**Q7(b)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Explain about serialization and externalization and mention the methods used in both

</summary>

**Serialization** converts an object's state into a byte stream for disk storage or network transfer, while deserialization reconstructs the object in memory. **Externalization** is a manual alternative where the programmer explicitly controls which fields are written and read.

**Methods used in serialization.** A class implements the marker interface `java.io.Serializable` (which declares no methods) and uses `ObjectOutputStream.writeObject(Object obj)` and `ObjectInputStream.readObject()`. For custom serialization of `transient` or sensitive fields, the class can define `private void writeObject(ObjectOutputStream out)` and `private void readObject(ObjectInputStream in)`, calling `defaultWriteObject()` and `defaultReadObject()`.

**Methods used in externalization.** A class implements `java.io.Externalizable`, which extends `Serializable` and requires a `public` no-argument constructor. The programmer must override `writeExternal(ObjectOutput out)` and `readExternal(ObjectInput in)` to serialize and deserialize selected fields in matching order.

| Feature | Serialization (`Serializable`) | Externalization (`Externalizable`) |
|---|---|---|
| Interface and methods | Marker interface; uses `writeObject()` and `readObject()` | Subinterface declaring `writeExternal()` and `readExternal()` |
| Mechanism | Automatic object-graph traversal via JVM reflection | Manual field-by-field reading and writing |
| Constructor behavior | Skips class constructor; runs nearest non-`Serializable` superclass no-arg constructor | Requires and calls the class's `public` no-arg constructor before `readExternal()` |
| `transient` keyword | Excluded fields restore to default (`null`, `0`, `false`) | Ignored unless omitted manually in `writeExternal()` |
| Stream overhead | Higher, because full class metadata is saved | Lower when writing only required fields |

Use `Serializable` for standard persistence of full object graphs such as a `Student` referencing an `Address`, and choose `Externalizable` when you need compact binary streams or strict field-level control.

</details>

<details>
<summary>

**Q8(b)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Write a program, to specify the name of the source file and the destination file and copy the contents of file from source to destination.

</summary>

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

</details>

<details>
<summary>

**Q3(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using the PrintWriter Class, develop a program to save the contents provided within the program itself.

</summary>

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

</details>

<details>
<summary>

**Q4(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using StringTokenizer class, display all the tokens by splitting them into protocol, host-name, port , path and searchword of the given address.
For example: String, address = "http://www.gallant.com:8080/Find?noble";
Format is: protocol: // hostname [ : port ] / path [ ? searchwords ]

</summary>

**Idea.** The `java.util.StringTokenizer` class splits a string into sequential tokens using single-character delimiters. For the format `protocol: // hostname [ : port ] / path [ ? searchwords ]`, passing `":/?"` as the delimiter set separates every component, while passing `true` as the third argument returns each delimiter token so optional `port` and `searchwords` fields are identified accurately.

```java
import java.util.StringTokenizer;

public class AddressTokenizer {
    public static void main(String[] args) {
        String address = "http://www.gallant.com:8080/Find?noble";
        StringTokenizer st = new StringTokenizer(address, ":/?", true);

        String protocol = st.nextToken();
        st.nextToken(); // ':'
        st.nextToken(); // '/'
        st.nextToken(); // '/'
        String hostname = st.nextToken();

        String port = "Not specified";
        String path = "";
        String searchwords = "Not specified";

        while (st.hasMoreTokens()) {
            String delim = st.nextToken();
            if (delim.equals(":") && st.hasMoreTokens()) {
                port = st.nextToken();
            } else if (delim.equals("/") && st.hasMoreTokens()) {
                String segment = st.nextToken();
                path = path.isEmpty() ? segment : path + "/" + segment;
            } else if (delim.equals("?") && st.hasMoreTokens()) {
                searchwords = st.nextToken();
            }
        }

        System.out.println("Protocol    : " + protocol);
        System.out.println("Hostname    : " + hostname);
        System.out.println("Port        : " + port);
        System.out.println("Path        : " + path);
        System.out.println("Searchwords : " + searchwords);
    }
}
```

```text
Protocol    : http
Hostname    : www.gallant.com
Port        : 8080
Path        : Find
Searchwords : noble
```

**Trace on the sample address.**

1. Calling `new StringTokenizer(address, ":/?", true)` treats `:`, `/`, and `?` as independent single-character delimiters (unlike the one-argument constructor that splits only on whitespace) and retains each delimiter character as a token.
2. The first `nextToken()` call reads `"http"` into `protocol`. The next three `nextToken()` calls consume `":"`, `"/"`, and `"/"`, and the fifth call reads `"www.gallant.com"` into `hostname`.
3. The `while (st.hasMoreTokens())` loop inspects each remaining delimiter before reading the value that follows it. First it reads `":"` and assigns `"8080"` to `port`. Next it reads `"/"` and assigns `"Find"` to `path`, appending further segments with `"/"` if a deeper path is given. Finally it reads `"?"` and assigns `"noble"` to `searchwords`.
4. Every call to `nextToken()` advances the internal cursor and decreases `countTokens()` by one until `hasMoreTokens()` returns `false`.

**Why `returnDelims` is used.** Passing `true` handles URLs where the optional port or search word is omitted, because the preceding delimiter (`:` or `?`) tells the loop which field follows. If all five components are always present, `new StringTokenizer(address, ":/?")` skips consecutive delimiters such as `://` automatically and yields all five tokens in five consecutive `nextToken()` calls.

</details>

<details>
<summary>

**Q6(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Develop a program to serialize the Student Object state. Address is a POJO Class with the fields: HNo, streetName, city, pin. A Student is also a POJO Class with the fields: name, RNo, specialization, address where address is the reference object of Address. Assume the applicable data types.

</summary>

**Overview.** In Java, saving an object's runtime state to a byte stream requires implementing the `java.io.Serializable` marker interface. Because a `Student` instance holds a reference to an `Address` object, `ObjectOutputStream` recursively traverses the entire **object graph** during serialization and writes both objects into the same stream while preserving shared references. If either `Student` or `Address` fails to implement `Serializable`, `writeObject()` throws a `NotSerializableException`.

**POJO design and data types.** Both classes follow Plain Old Java Object (POJO) conventions with `private` fields, public no-argument and parameterized constructors, and getter and setter methods. In `Address`, `HNo`, `streetName`, and `city` use `String` to support alphanumeric door numbers and names, while `pin` uses `int` for the postal code. In `Student`, `name` and `specialization` use `String`, `RNo` uses `int` for the numeric roll number, and `address` holds the `Address` reference. Both classes declare `private static final long serialVersionUID = 1L;` so compatible class updates do not trigger `InvalidClassException` when reading previously saved files.

**Program to serialize and deserialize `Student` and `Address`.**

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;

class Address implements Serializable {
    private static final long serialVersionUID = 1L;
    private String HNo;
    private String streetName;
    private String city;
    private int pin;

    public Address() {}

    public Address(String HNo, String streetName, String city, int pin) {
        this.HNo = HNo;
        this.streetName = streetName;
        this.city = city;
        this.pin = pin;
    }

    public String getHNo() { return HNo; }
    public void setHNo(String HNo) { this.HNo = HNo; }
    public String getStreetName() { return streetName; }
    public void setStreetName(String streetName) { this.streetName = streetName; }
    public String getCity() { return city; }
    public void setCity(String city) { this.city = city; }
    public int getPin() { return pin; }
    public void setPin(int pin) { this.pin = pin; }

    @Override
    public String toString() {
        return HNo + ", " + streetName + ", " + city + " - " + pin;
    }
}

class Student implements Serializable {
    private static final long serialVersionUID = 1L;
    private String name;
    private int RNo;
    private String specialization;
    private Address address;

    public Student() {}

    public Student(String name, int RNo, String specialization, Address address) {
        this.name = name;
        this.RNo = RNo;
        this.specialization = specialization;
        this.address = address;
    }

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public int getRNo() { return RNo; }
    public void setRNo(int RNo) { this.RNo = RNo; }
    public String getSpecialization() { return specialization; }
    public void setSpecialization(String specialization) { this.specialization = specialization; }
    public Address getAddress() { return address; }
    public void setAddress(Address address) { this.address = address; }

    @Override
    public String toString() {
        return "Roll No: " + RNo + ", Name: " + name + ", Specialization: "
                + specialization + ", Address: [" + address + "]";
    }
}

public class StudentSerializationDemo {
    public static void main(String[] args) {
        Address addr = new Address("12-4-88", "MG Road", "Hyderabad", 500007);
        Student s1 = new Student("Aarav", 101, "AIML", addr);

        try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.ser"))) {
            out.writeObject(s1);
            System.out.println("Student object serialized to student.ser");
        } catch (IOException e) {
            e.printStackTrace();
        }

        try (ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.ser"))) {
            Student restored = (Student) in.readObject();
            System.out.println("Deserialized: " + restored);
        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

**Explanation.** In `main()`, `ObjectOutputStream` wraps `FileOutputStream` inside a `try-with-resources` block, and `out.writeObject(s1)` writes `s1` along with its referenced `Address` instance into `student.ser`. Closing the stream automatically releases the underlying file handle. Next, `ObjectInputStream` wraps `FileInputStream`, and `in.readObject()` reconstructs both the `Student` and `Address` objects from the byte stream; during deserialization, the JVM allocates memory directly and runs only the no-argument constructor of `Object`, the nearest non-`Serializable` superclass, rather than the constructors of `Student` or `Address`. Finally, casting the returned `Object` back to `Student` and printing `restored` confirms that all fields, including the nested `address`, are restored accurately.

</details>

<details>
<summary>

**Q6(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What is an Object Graph that is applicable to serialization. How is it achieved that the given object variables NOT get serialized from the plain object.

</summary>

**Object Graph in Serialization.** In Java, objects rarely exist in isolation and often hold references to other objects. When `ObjectOutputStream.writeObject()` serializes a root object, it recursively traverses every object reachable through non-`transient` references and writes the entire connected network into the byte stream while preserving shared references. This connected web of objects is called the **object graph**.

```mermaid
flowchart LR
  S["Student Object"] -->|"references"| A["Address Object"]
  S -->|"ObjectOutputStream"| B["Byte Stream (.ser)"]
  A -->|"serialized in graph"| B
  B -->|"ObjectInputStream"| R["Restored Student and Address"]
```

**Why Serializable is required across the graph.** Every class whose objects appear in the reachable object graph must implement the `java.io.Serializable` marker interface. For example, if a `Student` object holds an `Address` reference, both `Student` and `Address` must implement `Serializable`. If any reachable non-`transient` object is not serializable, `writeObject()` fails at runtime with `NotSerializableException`.

**Preventing object variables from being serialized.** When specific fields in a plain `Serializable` object must not be written to the stream—such as passwords, exam PINs, or non-serializable helper references—Java provides three mechanisms:

1. **The `transient` keyword:** Declaring an instance field `transient` instructs `ObjectOutputStream` to skip it completely. During deserialization with `ObjectInputStream.readObject()`, `transient` fields are initialized to their type defaults (`null` for references, `0` for numeric types, `false` for `boolean`).
2. **The `static` modifier:** Because `static` variables belong to the class rather than any object instance, serialization ignores them automatically; after deserialization, they reflect the current class value in the receiving JVM.
3. **Custom hooks or `Externalizable`:** Defining `private void writeObject(ObjectOutputStream out)` or implementing `Externalizable` lets the programmer explicitly omit or transform selected fields.

**Example.** Here, `Address` is serialized as part of the `Student` object graph, while `examPin` (`transient`) and `college` (`static`) are excluded from the stream.

```java
import java.io.*;

class Address implements Serializable {
    private static final long serialVersionUID = 1L;
    String city;

    Address(String city) {
        this.city = city;
    }
}

class Student implements Serializable {
    private static final long serialVersionUID = 1L;
    int rollNo;
    Address address;              // Serialized as part of the object graph
    transient String examPin;     // Excluded from serialization (restored as null)
    static String college = "OU"; // Belongs to class; not serialized

    Student(int rollNo, Address address, String examPin) {
        this.rollNo = rollNo;
        this.address = address;
        this.examPin = examPin;
    }
}
```

**Conclusion.** Thus, serialization saves the entire reachable object graph automatically, while `transient` (and `static`) exclude sensitive or non-serializable variables from the byte stream.

</details>

## Short answer (1 to 3 marks)

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is an Iterator? How is it different from ListIterator?

</summary>

An **`Iterator`** is a cursor in `java.util` that traverses any `Collection` sequentially without exposing its internal structure.

| Feature | `Iterator` | `ListIterator` |
|---|---|---|
| Scope | All `Collection` types | `List` implementations only |
| Direction | Forward only | Forward and backward |
| Modification | `remove()` only | `remove()`, `set()`, `add()` |
| Index access | None | `nextIndex()`, `previousIndex()` |

Use `Iterator` for general forward traversal across sets, queues, or lists, and `ListIterator` when bidirectional traversal, element replacement, or index positions in a `List` are needed.

</details>

<details>
<summary>

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between InputStream and Reader?

</summary>

Both `InputStream` and `Reader` are abstract `java.io` input superclasses differing in the data unit they read.

| Feature | `InputStream` | `Reader` |
|---|---|---|
| Data unit | 8-bit raw byte (`0`–`255`) | 16-bit Unicode char (`0`–`65535`) |
| Target data | Images, audio, binary records | Plain text, CSV, config files |
| Encoding | None; transfers raw bytes | Decodes bytes via character encoding |
| `read()` output | Byte value or `-1` | Character code or `-1` |

Use `InputStream` for binary data that must remain unchanged, and `Reader` for text requiring character encoding.

</details>

<details>
<summary>

**Q1** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

Write a short notes on Map.Entry interface and what are the methods that give you access to a map entry.

</summary>

**`Map.Entry`** is a nested interface in `java.util.Map` representing a single key-value pair. Calling `entrySet()` on a map returns a set of `Map.Entry` objects for direct traversal without repeated `get()` lookups.

Its three core access methods are:
- **`getKey()`:** returns the entry's key.
- **`getValue()`:** returns the entry's value.
- **`setValue(V value)`:** updates the value in place.

For example, looping over `marks.entrySet()` lets you read `entry.getKey()` and update a score via `entry.setValue(90)`.

</details>

<details>
<summary>

**Q2** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

Mention the reason why type wrappers are needed.

</summary>

Java primitive types store raw values rather than objects, whereas object-oriented APIs such as the Collection Framework (`ArrayList`, `HashMap`) and generics work exclusively with objects. **Type wrapper classes** in `java.lang` (such as `Integer`, `Double`, and `Character`) enclose a primitive value inside an immutable `Object` so it can be stored in collections, represent `null`, and use utility conversion methods like `Integer.parseInt("42")`. For example, `ArrayList<Integer>` stores `int` values via autoboxing, which a primitive `int` cannot do directly.

</details>

<details>
<summary>

**Q5** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

File defines many methods that obtain the standard properties of a File object, list the various File properties.

</summary>

A `java.io.File` object represents an abstract pathname on disk and exposes methods to inspect its standard properties without opening a stream. Key properties include existence (`exists()`), file or directory name (`getName()`), full filesystem path (`getAbsolutePath()`), byte size (`length()`), read and write permissions (`canRead()`, `canWrite()`), entry type (`isFile()`, `isDirectory()`), and directory entries (`listFiles()`). For example, `folder.isDirectory()` and `folder.length()` check whether a path is a folder and report its byte size.

</details>

<details>
<summary>

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What is the important difference between the List implementations, ArrayList and Vector.

</summary>

Both `ArrayList` and `Vector` implement `List` using dynamic arrays, differing mainly in thread synchronization and growth policy.

| Property | `ArrayList` | `Vector` |
|---|---|---|
| Synchronization | Non-synchronized (faster) | Synchronized per method |
| Capacity growth | Grows by 50% | Doubles (100%) or `capacityIncrement` |
| Cursors | `Iterator`, `ListIterator` | `Enumeration`, `Iterator`, `ListIterator` |
| Status | Modern Java 1.2 class | Legacy Java 1.0 class |

Use `ArrayList` for standard single-threaded applications, and reserve `Vector` only for legacy code requiring method-level synchronization.

</details>
