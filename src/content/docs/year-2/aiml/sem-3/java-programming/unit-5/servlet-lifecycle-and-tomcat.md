---
title: "Servlet Architecture, Life Cycle, and Tomcat"
description: "How Java servlets run inside Apache Tomcat, their life cycle methods, the javax.servlet API, and deployment configuration."
---

Static web pages send the same file to every visitor, so web applications need server-side programs that read user input, query databases, and generate custom responses. A **servlet** is a Java class that performs this server-side work inside a **servlet container** such as Apache Tomcat. While HTTP-specific handling with `HttpServlet`, `doGet()`, and `doPost()` is covered in [HTTP Servlets: Handling Requests and Responses](../http-servlets-requests-and-responses/), every Java servlet shares the same core architecture and life cycle in `javax.servlet`.

:::note[Definition]
A **servlet** is a server-side Java component implementing `javax.servlet.Servlet` that runs inside a web container's JVM to receive client requests and return dynamic responses.
:::

## Servlets vs CGI

Before servlets, web servers relied on the **Common Gateway Interface (CGI)**, which launches a separate operating-system process for every incoming request. Creating and tearing down a native process per request consumes heavy memory and CPU time when hundreds of users connect at once.

A servlet container avoids this bottleneck by keeping one JVM process alive and assigning each incoming request to a lightweight thread, using the concurrency model described in [Java Thread Model and Creating Threads](../../unit-2/multithreading-and-thread-lifecycle/). Because the servlet class stays loaded in memory across requests, initialization happens once rather than on every hit.

| Aspect | CGI | Java Servlets |
|---|---|---|
| Execution model | New OS process per request | Lightweight thread per request in one JVM |
| Memory overhead | High under concurrent traffic | Low, since one instance serves many threads |
| Portability | Tied to OS and native binaries | Platform-independent Java bytecode |
| Shared state | Difficult across isolated processes | Shared easily via `ServletContext` and pools |

## The servlet life cycle

Unlike a desktop program, a servlet has no `main()` method. Instead, the servlet container controls when the class loads, initializes, processes requests, and shuts down.

```mermaid
flowchart LR
  A["Load & Instantiate"] --> B["init(ServletConfig)"]
  B --> C["service(req, res)"]
  C --> D(["More requests?"])
  D -- "Yes" --> C
  D -- "No" --> E["destroy()"]
  E --> F["Garbage Collection"]
```

Each phase happens in a strict order controlled by the container:

1. **Loading and instantiation:** When the server starts (if preloading is configured) or when the first matching request arrives, the container loads the servlet class and calls its public no-argument constructor once.
2. **Initialization with `init()`:** Immediately after instantiation, the container calls `init(ServletConfig config)` once so the servlet can read startup parameters and acquire resources such as database connections before serving traffic.
3. **Request handling with `service()`:** For every client request, a container worker thread invokes `service(ServletRequest req, ServletResponse res)` to read request data and write the response concurrently.
4. **Destruction with `destroy()`:** When the application reloads or Tomcat shuts down, the container waits for active request threads to finish and calls `destroy()` once so the servlet can close open streams or pools.
5. **Garbage collection:** After `destroy()` returns, the container drops its reference to the servlet object, allowing the JVM garbage collector to reclaim its memory.

## Core javax.servlet API

The `javax.servlet` package defines the protocol-independent contracts between a servlet and its container. Most custom servlets extend `GenericServlet` rather than implementing `Servlet` directly, because `GenericServlet` already implements the boilerplate life-cycle methods and leaves only `service()` abstract.

| API Type | Kind | Role in the container |
|---|---|---|
| `Servlet` | Interface | Declares `init()`, `service()`, `destroy()`, `getServletConfig()`, and `getServletInfo()` |
| `GenericServlet` | Abstract class | Implements `Servlet` and `ServletConfig`; subclasses override `service()` |
| `ServletRequest` | Interface | Exposes client input streams, attributes, and `getParameter()` values |
| `ServletResponse` | Interface | Provides `getWriter()` and `getOutputStream()` to send output |
| `ServletConfig` | Interface | Supplies one servlet's init parameters and a link to `ServletContext` |
| `ServletContext` | Interface | Represents the entire web application for shared attributes and logging |

Notice the scope boundary between the two configuration interfaces. The container creates one `ServletConfig` object per servlet declaration, whereas it creates a single `ServletContext` object shared by every servlet inside the same deployed web application.

## Deploying in Apache Tomcat

Apache Tomcat is an open-source servlet container that expects each web application inside its `webapps/` folder to follow a fixed directory layout. Files placed directly in the application root (such as HTML pages) are publicly reachable, while compiled `.class` files, dependency JARs, and deployment descriptors live inside `WEB-INF/`, which Tomcat blocks clients from fetching directly.

```text title="Tomcat webapps directory layout"
webapps/
└── campusapp/
    ├── index.html
    └── WEB-INF/
        ├── web.xml
        ├── classes/
        │   └── com/example/GreetingServlet.class
        └── lib/
            └── dependency.jar
```

Tomcat discovers servlets and maps URL paths to them in two ways: through XML entries in `WEB-INF/web.xml` (the **deployment descriptor**) or through the `@WebServlet` annotation directly above the class declaration. Both approaches also let you attach initialization parameters that the servlet reads at runtime with `getInitParameter()`.

## Worked example: GreetingServlet with parameters

The following `GenericServlet` reads a fixed department name from its `ServletConfig` initialization parameters during `init()`, then reads a dynamic `student` query parameter from each incoming `ServletRequest` using `getParameter()`. Calling `super.init(config)` inside `init(ServletConfig config)` is required so `GenericServlet` stores the configuration reference for later use.

```java title="GreetingServlet.java"
package com.example;

import java.io.IOException;
import java.io.PrintWriter;
import javax.servlet.GenericServlet;
import javax.servlet.ServletConfig;
import javax.servlet.ServletException;
import javax.servlet.ServletRequest;
import javax.servlet.ServletResponse;
import javax.servlet.annotation.WebInitParam;
import javax.servlet.annotation.WebServlet;

@WebServlet(
    name = "GreetingServlet",
    urlPatterns = {"/greet"},
    initParams = {
        @WebInitParam(name = "department", value = "AIML")
    }
)
public class GreetingServlet extends GenericServlet {
    private String department;

    @Override
    public void init(ServletConfig config) throws ServletException {
        super.init(config);
        department = config.getInitParameter("department");
    }

    @Override
    public void service(ServletRequest req, ServletResponse res)
            throws ServletException, IOException {
        String student = req.getParameter("student");
        if (student == null || student.isBlank()) {
            student = "Guest";
        }
        res.setContentType("text/plain");
        PrintWriter out = res.getWriter();
        out.println("Welcome " + student + " to the " + department + " lab!");
    }
}
```

If you prefer XML configuration over annotations, omit `@WebServlet` from the Java class and register the same mapping and initialization parameter in `WEB-INF/web.xml`.

```xml title="WEB-INF/web.xml"
<web-app xmlns="http://xmlns.jcp.org/xml/ns/javaee" version="4.0">
  <servlet>
    <servlet-name>GreetingServlet</servlet-name>
    <servlet-class>com.example.GreetingServlet</servlet-class>
    <init-param>
      <param-name>department</param-name>
      <param-value>AIML</param-value>
    </init-param>
  </servlet>
  <servlet-mapping>
    <servlet-name>GreetingServlet</servlet-name>
    <url-pattern>/greet</url-pattern>
  </servlet-mapping>
</web-app>
```

Deploying `campusapp` to Tomcat and requesting `http://localhost:8080/campusapp/greet?student=Asha` produces the following output.

```text title="Output"
Welcome Asha to the AIML lab!
```

:::caution[Common mistake]
Storing per-request user data in servlet instance fields, or forgetting `super.init(config)` when overriding `init(ServletConfig)`. Because Tomcat reuses one servlet instance across concurrent threads, request-specific values in instance fields overwrite one another across users, and missing `super.init(config)` leaves `getServletConfig()` returning `null`.
:::

<!-- pyqs:start -->
## Previous year questions from this unit

<details>
<summary>Show 5 question(s)</summary>

**Q5(b)** · <span class="pyq-badge medium">6 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

Using java swing GUI, develop a program to form a pattern of series of 5 terms where each term is separated by a comma( ',') from the provided seed and the step/increment values. The 1st term is seed value and any of the next term is the sum of step value and the previous term. The GUI will have a total of 4 components: 2 Text Fields, a Button and a Label which should appear in the same order. The first TextField is meant for entering the seed and the second Text field is for step value. When the button is clicked, the series of the pattern should be displayed in the label. [For Example, seed is 8 and the step is 4, the pattern would look like as: 8, 12, 16, 20, 24]

**Q7(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

What is MVC architecture? How does Java swing make use of it?

**Q8(a)** · <span class="pyq-badge medium">5 marks</span> · Nov 2025, Class Test-II (CSE)

What type of event handling mechanism is used by Swing, explain in detail.

**Q1(d)** · <span class="pyq-badge short">2 marks</span> · Dec 2024 / Jan 2025, Main (CSE)

What do you understand about the MVC pattern applicable to java swing GUI models

**Q4** · <span class="pyq-badge short">2 marks</span> · Nov 2025, Class Test-II (CSE)

What is the difference between a checkbox and a radio button?

</details>

[Open the unit PYQ page with answers](../pyqs/)
<!-- pyqs:end -->
