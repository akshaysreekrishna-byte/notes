---
title: "HTTP Servlets: Handling Requests and Responses"
description: "Handling HTTP GET and POST requests, reading headers and parameters, and writing responses with javax.servlet.http."
---

While `GenericServlet` handles protocol-independent requests and Tomcat deployment (see [Servlet Architecture, Life Cycle, and Tomcat](../servlet-lifecycle-and-tomcat/)), web applications communicate over HTTP and need access to request methods, headers, cookies, and sessions. The `javax.servlet.http` package extends the base servlet contract specifically for HTTP traffic.

:::note[Definition]
`HttpServlet` is an abstract class in `javax.servlet.http` whose `service()` method inspects the HTTP request method and dispatches calls to handler methods such as `doGet()` and `doPost()`.
:::

## Core javax.servlet.http types

Extending `HttpServlet` gives a servlet access to HTTP-specific request, response, and state-tracking objects managed by the container.

| Type | Role in HTTP handling |
|---|---|
| `HttpServlet` | Abstract base class that routes HTTP verbs to `doGet()`, `doPost()`, and related methods |
| `HttpServletRequest` | Exposes query/form parameters, HTTP headers (`getHeader()`), cookies, and the session |
| `HttpServletResponse` | Sets status codes, MIME type (`setContentType()`), character output (`getWriter()`), and redirects |
| `HttpSession` | Stores user-specific attributes across multiple requests from the same browser |
| `Cookie` | Holds a small name-value pair stored on the client and sent back in later requests |

## Handling GET, POST, and responses

Browsers use HTTP `GET` to fetch pages with parameters in the URL query string, and `POST` to submit form or login data in the request body. Overriding `doGet()` and `doPost()` lets one servlet serve a form on `GET` and process submitted data on `POST` without writing method-dispatch logic yourself.

Inside a handler, `setContentType("text/html")` sets the response MIME header before calling `getWriter()` to stream HTML back to the client. Alternatively, calling `sendRedirect(url)` sends an HTTP 302 response that instructs the browser to request a different URL.

```java title="LoginServlet.java"
import java.io.IOException;
import java.io.PrintWriter;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;

@WebServlet("/login")
public class LoginServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        resp.setContentType("text/html");
        PrintWriter out = resp.getWriter();
        String agent = req.getHeader("User-Agent");
        out.println("<html><body><p>Client: " + agent + "</p>");
        out.println("<form method='post' action='login'>");
        out.println("User: <input name='user'><button type='submit'>Sign in</button>");
        out.println("</form></body></html>");
    }

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        String user = req.getParameter("user");
        if (user == null || user.isBlank()) {
            resp.sendRedirect("login");
            return;
        }
        HttpSession session = req.getSession();
        session.setAttribute("user", user);
        resp.addCookie(new Cookie("lastUser", user));
        resp.setContentType("text/html");
        resp.getWriter().println("<h3>Welcome, " + user + "</h3>");
    }
}
```

:::caution[Common mistake]
Calling `resp.getWriter()` and writing response body text before `resp.sendRedirect(...)` throws an `IllegalStateException` once the response is committed, because redirects use HTTP status headers.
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
