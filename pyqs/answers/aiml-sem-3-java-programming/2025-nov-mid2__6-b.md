Objects in a Java collection cannot be sorted with `Collections.sort()` or `list.sort()` unless Java knows how to compare two instances. The framework provides two interfaces for ordering: `Comparable` for natural order and `Comparator` for custom order.

**1. `Comparable<T>` (Natural Ordering).** Located in `java.lang`, `Comparable` is implemented by the class itself, which overrides `compareTo(T other)`. It returns a negative integer, zero, or a positive integer when `this` is less than, equal to, or greater than `other`. It defines one default sort order for the class.

**2. `Comparator<T>` (Custom Ordering).** Located in `java.util`, `Comparator` is implemented externally (as a separate class, anonymous class, or lambda) by overriding `compare(T a, T b)`. It supports multiple sort orders without modifying the target class and is preferred when sorting by different attributes such as last name or balance.

| Feature | `Comparable<T>` | `Comparator<T>` |
|---|---|---|
| Package | `java.lang` | `java.util` |
| Method | `compareTo(T other)` | `compare(T a, T b)` |
| Sort sequences | Single natural order | Multiple custom orders |
| Target class change | Class must implement it | Target class stays unchanged |

**Snippet to sort `Account` objects by last name using `Comparator`.**

```java
import java.util.*;

class Account {
    int accountNo;
    String firstName;
    String lastName;

    Account(int accountNo, String firstName, String lastName) {
        this.accountNo = accountNo;
        this.firstName = firstName;
        this.lastName = lastName;
    }

    @Override
    public String toString() {
        return accountNo + ": " + firstName + " " + lastName;
    }
}

public class AccountSortDemo {
    public static void main(String[] args) {
        List<Account> accounts = new ArrayList<>(List.of(
            new Account(102, "Asha", "Verma"),
            new Account(101, "Kiran", "Rao"),
            new Account(103, "Meera", "Nair")
        ));

        Comparator<Account> byLastName = new Comparator<Account>() {
            @Override
            public int compare(Account a, Account b) {
                return a.lastName.compareToIgnoreCase(b.lastName);
            }
        };

        Collections.sort(accounts, byLastName);
        System.out.println(accounts);
    }
}
```

In this snippet, `byLastName` overrides `compare(Account a, Account b)` using `String.compareToIgnoreCase()`, sorting the list alphabetically by `lastName`.
