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
