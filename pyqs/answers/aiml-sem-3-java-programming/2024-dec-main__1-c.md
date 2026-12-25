Both `ArrayList` and `Vector` implement `List` using dynamic arrays, differing mainly in thread synchronization and growth policy.

| Property | `ArrayList` | `Vector` |
|---|---|---|
| Synchronization | Non-synchronized (faster) | Synchronized per method |
| Capacity growth | Grows by 50% | Doubles (100%) or `capacityIncrement` |
| Cursors | `Iterator`, `ListIterator` | `Enumeration`, `Iterator`, `ListIterator` |
| Status | Modern Java 1.2 class | Legacy Java 1.0 class |

Use `ArrayList` for standard single-threaded applications, and reserve `Vector` only for legacy code requiring method-level synchronization.
