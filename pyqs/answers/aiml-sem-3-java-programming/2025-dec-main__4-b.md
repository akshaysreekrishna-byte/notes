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
