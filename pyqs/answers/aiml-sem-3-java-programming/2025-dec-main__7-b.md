Converting a mixed `String` array into integers requires parsing each element with `Integer.parseInt()`. Because `Integer.parseInt()` throws the unchecked `NumberFormatException` whenever an element is non-numeric or `null`, placing the `try-catch` block **inside** the loop ensures that a single invalid string is caught and skipped without terminating the rest of the iteration.

```java
import java.util.Arrays;

public class StringArrayToInt {
    public static void main(String[] args) {
        String[] inputs = {"42", "hello", "15", "3.14", "-8", "", "100", null};
        int[] validNumbers = new int[inputs.length];
        int validCount = 0;
        int skippedCount = 0;

        for (String item : inputs) {
            try {
                int parsed = Integer.parseInt(item);
                validNumbers[validCount] = parsed;
                validCount++;
                System.out.println("Converted \"" + item + "\" -> " + parsed);
            } catch (NumberFormatException e) {
                skippedCount++;
                System.out.println("Skipped non-numeric value: \"" + item + "\"");
            }
        }

        int[] result = Arrays.copyOf(validNumbers, validCount);
        System.out.println("Valid integers: " + Arrays.toString(result));
        System.out.println("Total converted: " + validCount + ", skipped: " + skippedCount);
    }
}
```

**Sample Output.**

```text
Converted "42" -> 42
Skipped non-numeric value: "hello"
Converted "15" -> 15
Skipped non-numeric value: "3.14"
Converted "-8" -> -8
Skipped non-numeric value: ""
Converted "100" -> 100
Skipped non-numeric value: "null"
Valid integers: [42, 15, -8, 100]
Total converted: 4, skipped: 4
```

**Line-by-Line Explanation and Trace.**

1. **Mixed Array Initialization:** The `inputs` array combines valid integer strings (`"42"`, `"15"`, `"-8"`, `"100"`) with non-numeric values (`"hello"`, `"3.14"`, `""`, `null`) to test every failure case. Because `validNumbers` is allocated with length `inputs.length`, it can hold at most all elements if every string is valid.
2. **Placing `try` Inside the Loop:** Inside the enhanced `for` loop, `Integer.parseInt(item)` attempts decimal integer conversion. Placing `try-catch` inside the loop body isolates each element: if the `try` block wrapped the entire loop instead, the first invalid string (`"hello"`) would abort iteration immediately and skip `"15"`, `"-8"`, and `"100"`.
3. **Catching `NumberFormatException`:** `NumberFormatException` is an unchecked subclass of `IllegalArgumentException` and `RuntimeException`, so Java does not require a `throws` clause. Whenever `Integer.parseInt()` receives alphabetic text (`"hello"`), floating-point notation (`"3.14"`), an empty string (`""`), or `null`, it throws `NumberFormatException`. Control jumps to the `catch` block, which prints the skipped value, increments `skippedCount`, and lets the loop advance to the next element.
4. **Compacting the Output Array:** Valid integers are stored sequentially at `validNumbers[validCount++]`, while invalid entries leave `validCount` unchanged. After the loop finishes, `Arrays.copyOf(validNumbers, validCount)` slices out unused trailing zeros, returning `[42, 15, -8, 100]` with four converted and four skipped items.
