A one-dimensional integer array in Java is a fixed-length object that stores `int` values at contiguous zero-based indices. You can initialize it directly with a literal initializer or allocate it with `new int[5]` and assign values in a loop.

```java
public class ArrayInitDemo {
    public static void main(String[] args) {
        // Method 1: Array literal initializer
        int[] nums = {1, 2, 3, 4, 5};

        // Method 2: Explicit new with initializer
        int[] copy = new int[] {1, 2, 3, 4, 5};

        // Method 3: Allocate size 5, then fill with a loop
        int[] seq = new int[5];
        for (int i = 0; i < seq.length; i++) {
            seq[i] = i + 1;
        }

        // Traverse and print elements 1 through 5
        for (int value : nums) {
            System.out.print(value + " ");
        }
        System.out.println();
    }
}
```

```text
1 2 3 4 5
```

**Line-by-line explanation.**
- **Array literal (`int[] nums = {1, 2, 3, 4, 5};`):** Allocates a five-element `int` array on the heap and initializes indices `0` through `4` to `1` through `5` in a single statement. Java automatically sets `nums.length` to `5`.
- **Explicit `new` with initializer (`new int[] {1, 2, 3, 4, 5}`):** Creates and populates the same array explicitly, which works both at declaration and when reassigning an existing array variable.
- **Dynamic allocation and loop (`new int[5]`):** Allocates five contiguous `int` slots initialized to the default value `0`. The `for` loop iterates from index `0` up to `seq.length - 1` (`4`) and assigns `i + 1` to each slot.
- **Traversal (`for-each` loop):** Visits each element of `nums` from index `0` to `4` without an index variable and prints `1 2 3 4 5`.
