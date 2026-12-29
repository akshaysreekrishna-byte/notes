---
title: "Collection Framework Hierarchy and List Implementations"
description: "Core Java Collection Framework interfaces, iterators, ArrayList vs LinkedList internals, and sorting with Comparable and Comparator."
---

Plain Java arrays have a fixed size once created and offer no built-in methods to insert, delete, or search elements. The **Java Collection Framework (JCF)** in `java.util` solves this by providing a unified set of interfaces, resizable implementations, and sorting algorithms. Developers code against shared interfaces rather than tying programs to one concrete container.

:::note[Definition]
The **Java Collection Framework** is a standard architecture of interfaces, implementation classes, and algorithms in `java.util` for storing, traversing, and manipulating groups of objects as a single unit.
:::

## Core hierarchy and interfaces

Every standard single-element container sits beneath `Iterable` and `Collection`. Separating the contract from the storage class lets you swap an implementation without rewriting calling code. Set implementations, key-value maps, and legacy containers belong to companion branches covered in [Sets, Maps, and Legacy Collection Classes](../sets-maps-and-legacy-classes/).

```mermaid
flowchart TD
    I["Iterable"] --> C["Collection"]
    C --> L["List"]
    C --> S["Set"]
    C --> Q["Queue"]
    Q --> D["Deque"]
    L --> AL["ArrayList"]
    L --> LL["LinkedList"]
    D --> LL
```

Each core interface defines a distinct contract for ordering, duplicates, and access rules.

| Interface | Primary role | Duplicates and order | Key methods |
|---|---|---|---|
| `Iterable<E>` | Enables enhanced `for-each` loops | Depends on subtype | `iterator()` |
| `Collection<E>` | Root contract for element groups | Depends on subtype | `add()`, `remove()`, `size()`, `clear()` |
| `List<E>` | Positional sequence with indices | Allows duplicates; indexed order | `get()`, `set()`, `add(i, e)`, `indexOf()` |
| `Set<E>` | Mathematical set of unique items | Rejects duplicates; order varies | `add()`, `contains()`, `remove()` |
| `Queue<E>` | Waiting line processed at head | Allows duplicates; typically FIFO | `offer()`, `poll()`, `peek()` |
| `Deque<E>` | Double-ended queue at both ends | Allows duplicates; FIFO or LIFO | `addFirst()`, `addLast()`, `pollFirst()` |

## Traversing with Iterator and ListIterator

Collections use iterators to walk through elements without exposing internal arrays or linked nodes. Calling `remove()` on an iterator updates the cursor cleanly during traversal, whereas modifying a collection directly inside a `for-each` loop triggers `ConcurrentModificationException`. While `Iterator` works on every `Collection`, `ListIterator` is tailored specifically for `List` implementations.

| Feature | `Iterator<E>` | `ListIterator<E>` |
|---|---|---|
| Supported collections | All `Collection` types | `List` implementations only |
| Traversal direction | Forward only (`hasNext()`, `next()`) | Both directions (adds `hasPrevious()`, `previous()`) |
| Modification support | `remove()` only | `remove()`, `set()`, and `add()` |
| Index visibility | None | `nextIndex()` and `previousIndex()` |

The program below removes an element safely with `Iterator` and then updates values in reverse using `ListIterator`.

```java title="IteratorDemo.java"
import java.util.*;

public class IteratorDemo {
    public static void main(String[] args) {
        List<String> topics = new ArrayList<>(List.of("OOP", "Legacy", "Streams", "Generics"));

        Iterator<String> it = topics.iterator();
        while (it.hasNext()) {
            if (it.next().equals("Legacy")) {
                it.remove();
            }
        }

        ListIterator<String> lit = topics.listIterator(topics.size());
        while (lit.hasPrevious()) {
            int idx = lit.previousIndex();
            String val = lit.previous();
            if (val.equals("Streams")) {
                lit.set("I/O Streams");
            }
            System.out.println("Visited index " + idx + ": " + val);
        }
        System.out.println("Final list: " + topics);
    }
}
```

```text title="Output"
Visited index 2: Generics
Visited index 1: Streams
Visited index 0: OOP
Final list: [OOP, I/O Streams, Generics]
```

## ArrayList vs LinkedList

Both `ArrayList` and `LinkedList` implement `List`, permit `null` values, preserve insertion order, and are unsynchronized by default. Their performance diverges sharply because `ArrayList` packs elements into a contiguous dynamic array, while `LinkedList` chains doubly linked node objects across heap memory.

- **ArrayList backing:** A resizable `Object[]` array grows automatically (typically by 50 percent) when capacity fills, so reading `get(index)` jumps directly to a memory offset in constant time.
- **LinkedList backing:** Each element lives inside a node holding references to its previous and next nodes, implementing both `List` and `Deque` so insertions at either end avoid shifting elements.
- **Random access marker:** `ArrayList` implements the `RandomAccess` interface to advertise fast indexed loops, whereas `LinkedList` must walk node by node from the nearer end to reach an index.
- **Memory overhead:** `ArrayList` stores only object references in one array, while `LinkedList` allocates a separate node object with two extra pointers for every item.

| Operation or property | `ArrayList` | `LinkedList` |
|---|---|---|
| Internal structure | Resizable contiguous array | Doubly linked node chain |
| Random access `get(i)` | $O(1)$ | $O(n)$ |
| Insert or delete at start | $O(n)$ (shifts elements) | $O(1)$ (updates head pointer) |
| Append at end | Amortized $O(1)$ | $O(1)$ |
| Insert at known iterator node | $O(n)$ (shifts suffix) | $O(1)$ (relinks pointers) |
| Memory per element | One reference slot | Node object plus two pointers |

:::caution[Common mistake]
Calling `list.remove(item)` inside an enhanced `for` loop throws `ConcurrentModificationException` because the loop's hidden iterator detects an unexpected structural change. Always use `Iterator.remove()` or `removeIf()` when deleting during traversal.
:::

## Sorting with Comparable and Comparator

Objects in a `List` cannot be sorted with `Collections.sort()` or `list.sort()` unless Java knows how to order two instances. The framework splits this responsibility between natural ordering defined inside the class and external ordering rules supplied at the call site.

- **Comparable natural order:** A class implements `Comparable<T>` and overrides `compareTo(T other)` to define its single default order, returning negative, zero, or positive when `this` precedes, equals, or follows `other`.
- **Comparator custom order:** A separate object or lambda implements `Comparator<T>` via `compare(T a, T b)`, allowing multiple sort criteria such as name, marks, or descending order without modifying the target class.
- **Consistency with equals:** Keeping `compareTo` return zero only when `equals` returns `true` prevents subtle bugs if the same objects later move into sorted sets or maps.

The example below sorts `Student` records by their natural roll-number order and then resorts them by marks descending using a `Comparator`.

```java title="SortingDemo.java"
import java.util.*;

class Student implements Comparable<Student> {
    int rollNo;
    String name;
    int marks;

    Student(int rollNo, String name, int marks) {
        this.rollNo = rollNo;
        this.name = name;
        this.marks = marks;
    }

    @Override
    public int compareTo(Student other) {
        return Integer.compare(this.rollNo, other.rollNo);
    }

    @Override
    public String toString() {
        return rollNo + "-" + name + "(" + marks + ")";
    }
}

public class SortingDemo {
    public static void main(String[] args) {
        List<Student> students = new ArrayList<>(List.of(
            new Student(103, "Asha", 96),
            new Student(101, "Kiran", 82),
            new Student(102, "Meera", 91)
        ));

        Collections.sort(students);
        System.out.println("By rollNo: " + students);

        Comparator<Student> byMarksDesc = (a, b) -> Integer.compare(b.marks, a.marks);
        students.sort(byMarksDesc);
        System.out.println("By marks:  " + students);
    }
}
```

```text title="Output"
By rollNo: [101-Kiran(82), 102-Meera(91), 103-Asha(96)]
By marks:  [103-Asha(96), 102-Meera(91), 101-Kiran(82)]
```

:::caution[Common mistake]
Writing `return this.rollNo - other.rollNo;` inside `compareTo` or `compare` can overflow signed 32-bit integers and flip the sign when values have opposite signs. Use `Integer.compare(a, b)` or `Comparator.comparingInt(...)` instead.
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
