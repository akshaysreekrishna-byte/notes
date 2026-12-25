**Concept.** Default serialization saves every non-`transient`, non-`static` field directly, while `transient` fields are skipped and restored as `null` or `0`. When sensitive fields like passwords or PINs must be masked before storage and restored on load, a `Serializable` class implements custom serialization by defining two `private` callback methods: `writeObject(ObjectOutputStream out)` and `readObject(ObjectInputStream in)`. Although often described as overriding, these methods are `private` callbacks detected and invoked via reflection by the serialization streams rather than public methods from `Serializable`.

**Program for custom serialization using `writeObject()` and `readObject()`.**

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;

class UserAccount implements Serializable {
    private static final long serialVersionUID = 1L;
    private String username;
    private transient String password;

    public UserAccount(String username, String password) {
        this.username = username;
        this.password = password;
    }

    private void writeObject(ObjectOutputStream out) throws IOException {
        out.defaultWriteObject();
        String masked = "ENC:" + new StringBuilder(password).reverse();
        out.writeUTF(masked);
    }

    private void readObject(ObjectInputStream in) throws IOException, ClassNotFoundException {
        in.defaultReadObject();
        String stored = in.readUTF();
        String payload = stored.replaceFirst("^ENC:", "");
        this.password = new StringBuilder(payload).reverse().toString();
    }

    @Override
    public String toString() {
        return "UserAccount{username='" + username + "', password='" + password + "'}";
    }
}

public class CustomSerializationDemo {
    public static void main(String[] args) {
        UserAccount account = new UserAccount("ananya", "java2026");

        try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("account.ser"))) {
            out.writeObject(account);
            System.out.println("Serialized successfully.");
        } catch (IOException e) {
            e.printStackTrace();
        }

        try (ObjectInputStream in = new ObjectInputStream(new FileInputStream("account.ser"))) {
            UserAccount restored = (UserAccount) in.readObject();
            System.out.println("Restored: " + restored);
        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

**Trace and explanation.** In `UserAccount`, `password` is marked `transient` so Java's default reflection-based mechanism skips it and does not write the plain-text password to disk. When `out.writeObject(account)` runs in `main()`, `ObjectOutputStream` detects the `private` `writeObject()` method via reflection and invokes it automatically. Calling `out.defaultWriteObject()` first serializes all non-`transient` fields such as `username` using the standard stream protocol. Next, `writeObject()` reverses the password, prepends `"ENC:"`, and appends the masked string to the stream with `out.writeUTF()`.

During deserialization, `in.readObject()` skips `UserAccount`'s constructor, allocates memory, and invokes the `private` `readObject()` callback. Calling `in.defaultReadObject()` first populates `username` from the stream. Then `in.readUTF()` reads the custom string in the exact order it was written, strips the `"ENC:"` prefix, and reverses the characters back to `"java2026"`. Matching the write and read sequence strictly prevents stream corruption or `EOFException`. Thus, custom serialization protects sensitive `transient` fields or validates object invariants while keeping the automatic handling of regular `Serializable` fields intact.
