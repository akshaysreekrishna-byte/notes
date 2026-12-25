**Overview.** In Java, saving an object's runtime state to a byte stream requires implementing the `java.io.Serializable` marker interface. Because a `Student` instance holds a reference to an `Address` object, `ObjectOutputStream` recursively traverses the entire **object graph** during serialization and writes both objects into the same stream while preserving shared references. If either `Student` or `Address` fails to implement `Serializable`, `writeObject()` throws a `NotSerializableException`.

**POJO design and data types.** Both classes follow Plain Old Java Object (POJO) conventions with `private` fields, public no-argument and parameterized constructors, and getter and setter methods. In `Address`, `HNo`, `streetName`, and `city` use `String` to support alphanumeric door numbers and names, while `pin` uses `int` for the postal code. In `Student`, `name` and `specialization` use `String`, `RNo` uses `int` for the numeric roll number, and `address` holds the `Address` reference. Both classes declare `private static final long serialVersionUID = 1L;` so compatible class updates do not trigger `InvalidClassException` when reading previously saved files.

**Program to serialize and deserialize `Student` and `Address`.**

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;

class Address implements Serializable {
    private static final long serialVersionUID = 1L;
    private String HNo;
    private String streetName;
    private String city;
    private int pin;

    public Address() {}

    public Address(String HNo, String streetName, String city, int pin) {
        this.HNo = HNo;
        this.streetName = streetName;
        this.city = city;
        this.pin = pin;
    }

    public String getHNo() { return HNo; }
    public void setHNo(String HNo) { this.HNo = HNo; }
    public String getStreetName() { return streetName; }
    public void setStreetName(String streetName) { this.streetName = streetName; }
    public String getCity() { return city; }
    public void setCity(String city) { this.city = city; }
    public int getPin() { return pin; }
    public void setPin(int pin) { this.pin = pin; }

    @Override
    public String toString() {
        return HNo + ", " + streetName + ", " + city + " - " + pin;
    }
}

class Student implements Serializable {
    private static final long serialVersionUID = 1L;
    private String name;
    private int RNo;
    private String specialization;
    private Address address;

    public Student() {}

    public Student(String name, int RNo, String specialization, Address address) {
        this.name = name;
        this.RNo = RNo;
        this.specialization = specialization;
        this.address = address;
    }

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public int getRNo() { return RNo; }
    public void setRNo(int RNo) { this.RNo = RNo; }
    public String getSpecialization() { return specialization; }
    public void setSpecialization(String specialization) { this.specialization = specialization; }
    public Address getAddress() { return address; }
    public void setAddress(Address address) { this.address = address; }

    @Override
    public String toString() {
        return "Roll No: " + RNo + ", Name: " + name + ", Specialization: "
                + specialization + ", Address: [" + address + "]";
    }
}

public class StudentSerializationDemo {
    public static void main(String[] args) {
        Address addr = new Address("12-4-88", "MG Road", "Hyderabad", 500007);
        Student s1 = new Student("Aarav", 101, "AIML", addr);

        try (ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.ser"))) {
            out.writeObject(s1);
            System.out.println("Student object serialized to student.ser");
        } catch (IOException e) {
            e.printStackTrace();
        }

        try (ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.ser"))) {
            Student restored = (Student) in.readObject();
            System.out.println("Deserialized: " + restored);
        } catch (IOException | ClassNotFoundException e) {
            e.printStackTrace();
        }
    }
}
```

**Explanation.** In `main()`, `ObjectOutputStream` wraps `FileOutputStream` inside a `try-with-resources` block, and `out.writeObject(s1)` writes `s1` along with its referenced `Address` instance into `student.ser`. Closing the stream automatically releases the underlying file handle. Next, `ObjectInputStream` wraps `FileInputStream`, and `in.readObject()` reconstructs both the `Student` and `Address` objects from the byte stream; during deserialization, the JVM allocates memory directly and runs only the no-argument constructor of `Object`, the nearest non-`Serializable` superclass, rather than the constructors of `Student` or `Address`. Finally, casting the returned `Object` back to `Student` and printing `restored` confirms that all fields, including the nested `address`, are restored accurately.
