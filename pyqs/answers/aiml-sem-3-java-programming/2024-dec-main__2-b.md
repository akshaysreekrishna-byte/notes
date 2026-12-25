**Method recursion** is a technique where a method calls itself on a smaller subproblem until it reaches a terminating **base case**. For a non-negative integer $n$, factorial is defined as $n! = n \times (n - 1)!$ with base cases $0! = 1$ and $1! = 1$.

```java title="FactorialRecursion.java"
public class FactorialRecursion {
    static long factorial(int n) {
        if (n <= 1) {
            return 1; // base case stops recursion
        }
        return n * factorial(n - 1); // recursive step
    }

    public static void main(String[] args) {
        int n = 5; // value provided within the program
        long result = factorial(n);
        System.out.println("Factorial of " + n + " = " + result);
    }
}
```

```text title="Output"
Factorial of 5 = 120
```

**Line-by-line explanation.**
- **`static long factorial(int n)`:** Declares a `static` method so `main()` can call it directly without creating an object, returning `long` to hold larger factorial products without `int` overflow.
- **`if (n <= 1) return 1;`:** Serves as the **base case**. When `n` reaches `1` (or starts at `0` or `1`), the method returns `1` immediately instead of making another call. Without a base case, infinite calls exhaust the call stack and throw `StackOverflowError`.
- **`return n * factorial(n - 1);`:** Performs the **recursive step**, multiplying `n` by the factorial of `n - 1`. Each call pushes a new stack frame storing its own parameter `n` until the base case returns.
- **`main(String[] args)`:** Assigns `int n = 5` inside the program, calls `factorial(n)`, stores the returned value in `result`, and prints `Factorial of 5 = 120`.

**Execution trace for `n = 5`.**
Calling `factorial(5)` pushes five stack frames downward until the base case is hit, then unwinds upward by multiplying each frame's `n` by the returned value:

1. `factorial(5)` waits for `5 * factorial(4)`
2. `factorial(4)` waits for `4 * factorial(3)`
3. `factorial(3)` waits for `3 * factorial(2)`
4. `factorial(2)` waits for `2 * factorial(1)`
5. `factorial(1)` hits `n <= 1` and returns `1`

Unwinding returns $2 \times 1 = 2$, then $3 \times 2 = 6$, then $4 \times 6 = 24$, and finally $5 \times 24 = 120$ to `main()`, which prints the final output.
