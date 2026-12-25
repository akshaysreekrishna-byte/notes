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
