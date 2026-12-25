```java
class Address {
    private String houseNo;
    private String streetName;
    private String city;

    public Address() {
    }

    public Address(String houseNo, String streetName, String city) {
        this.houseNo = houseNo;
        this.streetName = streetName;
        this.city = city;
    }

    public String getHouseNo() {
        return houseNo;
    }

    public void setHouseNo(String houseNo) {
        this.houseNo = houseNo;
    }

    public String getStreetName() {
        return streetName;
    }

    public void setStreetName(String streetName) {
        this.streetName = streetName;
    }

    public String getCity() {
        return city;
    }

    public void setCity(String city) {
        this.city = city;
    }
}

class Employee {
    private String name;
    private int id;
    private String designation;
    private Address address;

    public Employee() {
    }

    public Employee(String name, int id, String designation, Address address) {
        this.name = name;
        this.id = id;
        this.designation = designation;
        this.address = address;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getDesignation() {
        return designation;
    }

    public void setDesignation(String designation) {
        this.designation = designation;
    }

    public Address getAddress() {
        return address;
    }

    public void setAddress(Address address) {
        this.address = address;
    }
}
```

`Address` and `Employee` are written as **POJO** classes with `private` fields, constructors, and `public` getters and setters. `Employee` models **composition** (a **HAS-A** relationship) by holding an `Address` reference object in its `address` field. Parameterized constructors use `this` to resolve shadowing when assigning fields, while default no-argument constructors allow empty instance creation before updating properties through setters.
