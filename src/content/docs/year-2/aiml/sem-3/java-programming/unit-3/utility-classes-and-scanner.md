---
title: "Utility Classes: StringTokenizer, BitSet, Dates, Wrappers, and Scanner"
description: "Type wrapper classes, autoboxing, StringTokenizer, BitSet, Date, Calendar, GregorianCalendar, and Scanner in Java."
---

Primitive types in Java store raw values efficiently on the stack, whereas object-oriented APIs such as [the Collection Framework](../collection-framework-and-lists/) operate exclusively on objects. Java's `java.lang` wrapper classes bridge that gap, while `java.util` provides compact utility classes for tokenizing strings, packing boolean flags, manipulating calendar dates, and parsing formatted input.

## Type wrappers and autoboxing

A **wrapper class** encloses a primitive value inside an immutable `Object` so it can be stored in generic collections, hold `null`, and expose conversion methods. Every primitive type has a matching class in `java.lang`, with `Integer` and `Character` being the two whose names differ from their primitive keywords.

| Primitive | Wrapper class | Key parsing or utility method | Example usage |
|---|---|---|---|
| `byte` | `Byte` | `Byte.parseByte(String)` | Converts `"12"` to `byte` |
| `short` | `Short` | `Short.parseShort(String)` | Converts `"300"` to `short` |
| `int` | `Integer` | `Integer.parseInt(String)` | Converts `"42"` to `int` |
| `long` | `Long` | `Long.parseLong(String)` | Converts `"90000L"` digits |
| `float` | `Float` | `Float.parseFloat(String)` | Converts `"3.5"` to `float` |
| `double` | `Double` | `Double.parseDouble(String)` | Converts `"9.81"` to `double` |
| `char` | `Character` | `Character.isDigit(char)` | Tests whether a character is a digit |
| `boolean` | `Boolean` | `Boolean.parseBoolean(String)` | Returns `true` only for `"true"` |

Since Java 5, the compiler handles conversions automatically through **autoboxing** and **unboxing**. Autoboxing inserts a call such as `Integer.valueOf(n)` when assigning an `int` to an `Integer` reference, and unboxing inserts `obj.intValue()` when using a wrapper in arithmetic.

```java title="WrapperDemo.java"
import java.util.ArrayList;

public class WrapperDemo {
    public static void main(String[] args) {
        ArrayList<Integer> scores = new ArrayList<>();
        scores.add(85);                      // autoboxing: int -> Integer
        int first = scores.get(0);           // unboxing: Integer -> int
        double gpa = Double.parseDouble("8.75");
        boolean valid = Boolean.parseBoolean("true");
        System.out.println(first + ", " + gpa + ", " + valid + ", " + Character.isLetter('A'));
    }
}
```

```text title="Output"
85, 8.75, true, true
```

:::caution[Common mistake]
Comparing two `Integer` objects with `==` checks reference identity rather than value; because the JVM caches values from -128 to 127, `Integer.valueOf(200) == Integer.valueOf(200)` is `false`. Always compare wrappers with `equals()`, and avoid unboxing a `null` reference, which throws `NullPointerException`.
:::

## Tokenizing text with StringTokenizer

The `java.util.StringTokenizer` class splits a string into sequential substrings called **tokens** using a set of single-character delimiters. Unlike `String.split()` (covered alongside core methods in [String Class](../../unit-1/static-final-nested-and-strings/)), `StringTokenizer` treats each character in the delimiter string as an independent separator rather than a regular expression.

- **`StringTokenizer(String str)`:** splits `str` using default whitespace delimiters (space, tab, newline, carriage return, and form feed).
- **`StringTokenizer(String str, String delim)`:** treats every character in `delim` as an independent separator.
- **`StringTokenizer(String str, String delim, boolean returnDelims)`:** returns delimiter characters themselves as tokens when `returnDelims` is `true`.
- **`hasMoreTokens()` and `nextToken()`:** test whether another token remains and advance the cursor to return it.
- **`countTokens()`:** returns the remaining token count from the current cursor position, decreasing by one per `nextToken()` call.

| Feature | `StringTokenizer` | `String.split()` |
|---|---|---|
| Delimiter rule | Set of single characters | Regular expression pattern |
| Empty tokens | Consecutive delimiters are skipped | Preserved as `""` elements |
| Return style | Sequential cursor via `nextToken()` | Allocates a full `String[]` array |
| JDK status | Legacy class kept for compatibility | Preferred in new application code |

## Compact bit flags with BitSet

A `java.util.BitSet` represents a growable vector of boolean flags indexed by non-negative integers. Whereas a `boolean[]` typically uses one full byte (8 bits) per element in the JVM, `BitSet` packs 64 flags into each internal `long` word, consuming roughly one-eighth the memory for dense flag sets and expanding automatically when higher indices are set.

- **`set(int index)` and `clear(int index)`:** set the bit at `index` to `true` or reset it to `false`.
- **`get(int index)`:** returns the `boolean` state of the bit at `index` (returning `false` for unset high indices).
- **`and(BitSet other)`, `or(BitSet other)`, and `xor(BitSet other)`:** perform bitwise intersection, union, and symmetric difference, mutating the target `BitSet` in place.

```java title="BitSetDemo.java"
import java.util.BitSet;

public class BitSetDemo {
    public static void main(String[] args) {
        BitSet labA = new BitSet(8);
        BitSet labB = new BitSet(8);
        labA.set(1); labA.set(3); labA.set(5);
        labB.set(3); labB.set(4);

        BitSet both = (BitSet) labA.clone();
        both.and(labB);                      // intersection: {3}
        labA.or(labB);                       // union: {1, 3, 4, 5}
        labA.xor(both);                      // symmetric difference: {1, 4, 5}

        System.out.println("Both: " + both + ", Only one: " + labA);
    }
}
```

```text title="Output"
Both: {3}, Only one: {1, 4, 5}
```

## Legacy dates with Date, Calendar, and GregorianCalendar

The `java.util.Date` class wraps a millisecond timestamp from the Unix epoch (1 January 1970 UTC), though most of its field getters are deprecated in favor of `Calendar`. Because `Calendar` is abstract, programs call `Calendar.getInstance()` for the local calendar or instantiate `GregorianCalendar` directly.

1. **Create a calendar:** call `Calendar.getInstance()` for the current time, or `new GregorianCalendar(2026, Calendar.MARCH, 15)` for a specific date.
2. **Read fields:** call `get(Calendar.YEAR)`, `get(Calendar.MONTH)`, and `get(Calendar.DAY_OF_MONTH)` to inspect individual date components.
3. **Manipulate dates:** call `add(Calendar.DAY_OF_MONTH, 20)` to advance 20 days across month or year boundaries, or `roll(...)` to wrap only the target field.

```java title="CalendarDemo.java"
import java.util.Calendar;
import java.util.Date;
import java.util.GregorianCalendar;

public class CalendarDemo {
    public static void main(String[] args) {
        Date epochOffset = new Date(1_700_000_000_000L);
        GregorianCalendar exam = new GregorianCalendar(2024, Calendar.FEBRUARY, 28);
        boolean leap = exam.isLeapYear(exam.get(Calendar.YEAR));
        exam.add(Calendar.DAY_OF_MONTH, 2);

        System.out.println("Timestamp ms: " + epochOffset.getTime());
        System.out.println("2024 leap? " + leap + ", After +2 days: "
                + exam.get(Calendar.YEAR) + "-" + (exam.get(Calendar.MONTH) + 1)
                + "-" + exam.get(Calendar.DAY_OF_MONTH));
    }
}
```

```text title="Output"
Timestamp ms: 1700000000000
2024 leap? true, After +2 days: 2024-3-1
```

Notice that `Calendar.MONTH` is **zero-based** (0 for January through 11 for December), so formatting output requires adding 1 or passing constants such as `Calendar.FEBRUARY`. Modern JDK 8+ code prefers `java.time.LocalDate`, while `Date` and `GregorianCalendar` remain in legacy APIs.

## Parsing input with Scanner

The `java.util.Scanner` class parses primitive types and strings from `System.in`, a `String`, or a file by breaking input on a delimiter pattern (whitespace by default, changeable with `useDelimiter`). It combines tokenization and type conversion in one cursor-driven API.

- **`nextInt()`, `nextDouble()`, and `nextBoolean()`:** parse the next whitespace-delimited token as a primitive value, throwing `InputMismatchException` if the format does not match.
- **`hasNextInt()` and `hasNext()`:** look ahead without consuming input so loops can verify tokens safely before reading.
- **`next()` vs `nextLine()`:** `next()` reads up to the next delimiter, whereas `nextLine()` reads every character up to and including the line separator and returns the text without the newline.

```java title="ScannerWorkedExample.java"
import java.util.Scanner;

public class ScannerWorkedExample {
    public static void main(String[] args) {
        String input = "101 8.95\nAsha Rao\n";
        try (Scanner sc = new Scanner(input)) {
            int rollNo = sc.nextInt();
            double cgpa = sc.nextDouble();
            sc.nextLine();                   // consume trailing newline after 8.95
            String fullName = sc.nextLine();
            System.out.println(rollNo + " | " + cgpa + " | " + fullName);
        }
    }
}
```

```text title="Output"
101 | 8.95 | Asha Rao
```

:::caution[Common mistake]
Calling `nextLine()` immediately after `nextInt()` or `next()` returns an empty string because those token methods stop right before the trailing newline character. Insert a dummy `sc.nextLine()` before reading a full line, and avoid closing a `Scanner` attached to `System.in` until keyboard input finishes.
:::

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 20 question(s)</summary>

**Q4(b)** · <span class="pyq-badge medium">6 marks</span> · <span class="pyq-badge hot">Asked 2 times</span> Dec 2024 / Jan 2025, Main (CSE), Dec 2024 / Jan 2025, Main (CSE)

Write down the interface hierarchy of the Collection interface using a neat sketch. Write down all of the concrete class implementations available in the hierarchy with their salient characteristics.

**Q3(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Develop a program using PrintWriter to write employee records with employee_id, employee_name and salary into a text file.

**Q4(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is a BitSet? Explain with an appropriate example where using BitSet is more efficient than using a boolean array.

**Q4(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Differentiate between StringTokenizer and split() method. When would you prefer one over the other? Write a program to read a sentence from the user and split it in to words.

**Q6(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between BufferedReader and FileReader? Write a program that uses BufferedReader to count the number of lines in a file.

**Q6(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to implement custom serialization by overriding writeObject() and readObject() methods.

**Q3(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using the PrintWriter Class, develop a program to save the contents provided within the program itself.

**Q4(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using StringTokenizer class, display all the tokens by splitting them into protocol, host-name, port , path and searchword of the given address.
For example: String, address = "http://www.gallant.com:8080/Find?noble";
Format is: protocol: // hostname [ : port ] / path [ ? searchwords ]

**Q6(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Develop a program to serialize the Student Object state. Address is a POJO Class with the fields: HNo, streetName, city, pin. A Student is also a POJO Class with the fields: name, RNo, specialization, address where address is the reference object of Address. Assume the applicable data types.

**Q6(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What is an Object Graph that is applicable to serialization. How is it achieved that the given object variables NOT get serialized from the plain object.

**Q6(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Write a program that demonstrates Data Output Stream and Data Input Stream which writes and then reads back various types of data to and from a file.

**Q6(b)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Explain about comparator and comparable and also mention the snippet to sort accounts by last name using comparator.

**Q7(b)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Explain about serialization and externalization and mention the methods used in both

**Q8(b)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

Write a program, to specify the name of the source file and the destination file and copy the contents of file from source to destination.

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is an Iterator? How is it different from ListIterator?

**Q1(e)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the difference between InputStream and Reader?

**Q1(c)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What is the important difference between the List implementations, ArrayList and Vector.

**Q1** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

Write a short notes on Map.Entry interface and what are the methods that give you access to a map entry.

**Q2** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

Mention the reason why type wrappers are needed.

**Q5** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

File defines many methods that obtain the standard properties of a File object, list the various File properties.

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
