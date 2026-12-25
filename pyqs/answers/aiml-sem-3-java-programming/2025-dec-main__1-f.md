A **`static` initialization block** (`static { ... }`) initializes `static` class-level variables or executes one-time setup logic (such as setting shared configuration values) that cannot fit in a single declaration line. It runs automatically once in source order when the JVM loads and initializes the class, right after `static` fields receive default values and before `main()` or any constructor executes.

```java
public class StaticBlockDemo {
    static String bankCode;

    static {
        bankCode = "IFSC-101";
        System.out.println("Static block initialized: " + bankCode);
    }

    public static void main(String[] args) {
        System.out.println("Inside main");
    }
}
```
