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
