An **`Iterator`** is a cursor in `java.util` that traverses any `Collection` sequentially without exposing its internal structure.

| Feature | `Iterator` | `ListIterator` |
|---|---|---|
| Scope | All `Collection` types | `List` implementations only |
| Direction | Forward only | Forward and backward |
| Modification | `remove()` only | `remove()`, `set()`, `add()` |
| Index access | None | `nextIndex()`, `previousIndex()` |

Use `Iterator` for general forward traversal across sets, queues, or lists, and `ListIterator` when bidirectional traversal, element replacement, or index positions in a `List` are needed.
