The **ternary operator** (`?:`) is Java's conditional operator that takes three operands (`condition ? expr1 : expr2`) to select one of two values inline from a boolean condition. It provides a concise shorthand for a simple `if-else` expression. First, `condition` is evaluated; if it is `true`, `expr1` is evaluated and returned, otherwise `expr2` is evaluated and returned.

```java
public class TernaryDemo {
    public static void main(String[] args) {
        int a = 10, b = 25;
        int max = (a > b) ? a : b;
        System.out.println("Maximum: " + max);
    }
}
```
