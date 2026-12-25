Java uses the `final` modifier to lock down an inheritance hierarchy so subclasses cannot alter critical behavior or class invariants.

**Preventing a method from being overridden.** Declare an instance method with the `final` keyword in the superclass. Subclasses still inherit and invoke a `final` method, but attempting to redefine it in a subclass triggers a compile-time error. Why use it: marking a method `final` guarantees that essential logic, such as a security check or a template step, behaves identically across every subclass. Note that `private` methods are invisible to subclasses and `static` methods undergo method hiding rather than overriding, whereas `final` explicitly forbids overriding an inherited `public` or `protected` method.

**Preventing a class from being inherited.** Place the `final` keyword before the `class` declaration. No class can `extend` a `final` class, and any inheritance attempt fails at compile time. Java marks `java.lang.String` as `final` so no subclass can break its immutability or security guarantees.

**Example.**

```java
class AuthService {
    final void verifyToken() {
        System.out.println("Token verified");
    }
}

class CustomAuth extends AuthService {
    // Compile-time error: cannot override final method verifyToken()
}

final class SecurityConfig {
    String mode = "STRICT";
}

// Compile-time error: cannot inherit from final SecurityConfig

public class FinalDemo {
    public static void main(String[] args) {
        CustomAuth auth = new CustomAuth();
        auth.verifyToken();
        SecurityConfig cfg = new SecurityConfig();
        System.out.println("Mode: " + cfg.mode);
    }
}
```

In `FinalDemo`, `CustomAuth` inherits and invokes `verifyToken()` normally, while both overriding `verifyToken()` and extending `SecurityConfig` are rejected at compile time.

| Target | Syntax | Effect on subclasses |
|---|---|---|
| Method | `final void verifyToken()` | Inherited and callable, but cannot be overridden |
| Class | `final class SecurityConfig` | Cannot be extended with `extends` at all |
