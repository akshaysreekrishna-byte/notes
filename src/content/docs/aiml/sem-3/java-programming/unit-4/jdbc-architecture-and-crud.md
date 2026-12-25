---
title: "JDBC Architecture, Drivers, and CRUD Operations"
description: "How JDBC connects Java programs to relational and non-conventional databases, the four driver types, and step-by-step CRUD operations."
---

Java programs often need to store and retrieve persistent records in a database without rewriting code for every vendor. **JDBC (Java Database Connectivity)** solves this by providing a standard API in the `java.sql` package. Application code talks to JDBC interfaces, while a vendor-supplied driver handles the underlying database protocol.

:::note[Definition]
**JDBC** is a standard Java API in `java.sql` that connects Java applications to relational databases, executes SQL statements, and processes returned results independently of the database vendor.
:::

## JDBC Architecture and Core Components

A JDBC system follows either a **two-tier** or a **three-tier** model. In a two-tier architecture, the Java client communicates directly with the database server through a JDBC driver. In a three-tier architecture, the client sends requests to a middle tier such as [Servlets](../../unit-5/servlet-lifecycle-and-tomcat/), which validates business rules and forwards queries to the database.

```mermaid
flowchart LR
  App["Java Application"] --> API["JDBC API (Connection, Statement)"]
  API --> DM["DriverManager"]
  DM --> Drv["JDBC Driver (Type 1–4)"]
  Drv --> DB["Database Server"]
```

Four core abstractions in `java.sql` coordinate every database interaction:

- **`DriverManager`:** Manages registered JDBC drivers and returns a `Connection` object matching a given JDBC URL.
- **`Connection`:** Represents an active session with a database and acts as a factory for `Statement` and `PreparedStatement` objects.
- **`Statement` and `PreparedStatement`:** Send SQL commands to the database, where `PreparedStatement` precompiles parameterized queries with `?` placeholders.
- **`ResultSet`:** Holds the tabular rows returned by a `SELECT` query and maintains a cursor positioned before the first row.

## The Four JDBC Driver Types

A JDBC driver translates standard Java calls into database-specific commands. Drivers fall into four types based on how they reach the database and whether they rely on native code.

| Driver Type | Translation Mechanism | Performance | Portability |
|---|---|---|---|
| Type 1 (JDBC-ODBC) | Translates JDBC to ODBC calls | Slowest (two translation layers) | Low; removed in JDK 8 |
| Type 2 (Native-API) | Calls vendor C/C++ client libraries | Fast, but needs native binaries | Platform-dependent |
| Type 3 (Network) | Sends calls to middleware server | Moderate (extra network hop) | Pure Java on client |
| Type 4 (Pure Java) | Speaks database wire protocol directly | Fastest; no native overhead | Pure Java; standard choice |

Modern Java applications use **Type 4 thin drivers** packaged as JAR files on the classpath. Type 1 was removed in JDK 8, and Type 2 is reserved for legacy native libraries.

## Step-by-Step CRUD Operations

Every Create, Read, Update, and Delete (**CRUD**) task follows five repeatable steps using `try`-with-resources from [exception handling](../../unit-2/exception-handling-fundamentals/) so connections close cleanly even if a `SQLException` occurs.

1. **Load the driver and build the URL:** Since JDBC 4.0, drivers load automatically via the service provider mechanism, though legacy code calls `Class.forName("com.mysql.cj.jdbc.Driver")`; pair this with a URL such as `jdbc:mysql://localhost:3306/college`.
2. **Open a `Connection`:** Call `DriverManager.getConnection(url, user, password)` to establish the database session.
3. **Create a `Statement` or `PreparedStatement`:** Call `conn.createStatement()` for fixed static SQL, or `conn.prepareStatement(...)` with `?` placeholders bound via `setInt`, `setString`, or `setDouble` for parameterized queries.
4. **Execute the SQL command:** Call `executeUpdate()` for `INSERT`, `UPDATE`, and `DELETE` (returns affected row count), or `executeQuery()` for `SELECT` (returns a `ResultSet`).
5. **Read results and close:** Advance through rows with `while (rs.next())`, read columns by name or 1-based index, and let `try`-with-resources close all resources.

The following program runs all four CRUD operations on a `students` table (`id INT PRIMARY KEY, name VARCHAR(50), gpa DOUBLE`).

```java title="StudentCrudDemo.java"
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class StudentCrudDemo {
    public static void main(String[] args) {
        String url = "jdbc:mysql://localhost:3306/college";
        String user = "root";
        String pass = "secret";

        try (Connection conn = DriverManager.getConnection(url, user, pass)) {
            // 1. Create (INSERT)
            String insertSql = "INSERT INTO students (id, name, gpa) VALUES (?, ?, ?)";
            try (PreparedStatement ps = conn.prepareStatement(insertSql)) {
                ps.setInt(1, 101);
                ps.setString(2, "Asha");
                ps.setDouble(3, 8.9);
                System.out.println("Inserted rows: " + ps.executeUpdate());
            }

            // 2. Update (UPDATE)
            String updateSql = "UPDATE students SET gpa = ? WHERE id = ?";
            try (PreparedStatement ps = conn.prepareStatement(updateSql)) {
                ps.setDouble(1, 9.2);
                ps.setInt(2, 101);
                System.out.println("Updated rows: " + ps.executeUpdate());
            }

            // 3. Read (SELECT)
            String selectSql = "SELECT id, name, gpa FROM students WHERE id = ?";
            try (PreparedStatement ps = conn.prepareStatement(selectSql)) {
                ps.setInt(1, 101);
                try (ResultSet rs = ps.executeQuery()) {
                    while (rs.next()) {
                        System.out.println(rs.getInt("id") + " " + rs.getString("name") + " " + rs.getDouble("gpa"));
                    }
                }
            }

            // 4. Delete (DELETE)
            String deleteSql = "DELETE FROM students WHERE id = ?";
            try (PreparedStatement ps = conn.prepareStatement(deleteSql)) {
                ps.setInt(1, 101);
                System.out.println("Deleted rows: " + ps.executeUpdate());
            }
        } catch (SQLException e) {
            System.out.println("Database error: " + e.getMessage());
        }
    }
}
```

```text title="Output"
Inserted rows: 1
Updated rows: 1
101 Asha 9.2
Deleted rows: 1
```

:::caution[Common mistake]
Calling `rs.getString("name")` immediately after `executeQuery()` without calling `rs.next()` throws a `SQLException`, because the cursor starts before the first row. Also avoid concatenating user input into a plain `Statement`, which exposes the query to SQL injection; always bind parameters with `PreparedStatement`.
:::

## Connecting to Non-Conventional Databases

Non-conventional (NoSQL) databases store JSON-like documents, key-value pairs, or graphs instead of fixed relational tables. Because standard `java.sql` assumes schemas and SQL tables, Java applications connect to stores like MongoDB or Redis in two ways.

- **Native Java drivers:** Official vendor libraries connect directly over the store's native API, such as `MongoClients.create("mongodb://localhost:27017")` returning a `MongoCollection<Document>` to insert and query BSON documents.
- **JDBC wrappers and bridges:** Third-party Type 4 JDBC drivers translate SQL queries into NoSQL driver calls, exposing a `Connection` and `ResultSet` so existing JDBC-based reporting tools can query document or key-value stores.

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 6 question(s)</summary>

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Explain event delegation model with an example.

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Write a program to create a menu bar with File -> New, Open, Exit and show message on selecting each item.

**Q7(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

Create a GUI calculator using GridLayout that performs basic arithmetic operations on numbers 0-5 such as add, multiply and divide. Use event listeners for button clicks and display the result in a text field.

**Q5(a)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Why are the Layout managers important in GUI development. Describe all of the Layout managers used in swing development.

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Dec 2025 / Jan 2026, Main (AI&ML)

What is the delegation event model?

**Q3** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

What do adapter classes do?

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
