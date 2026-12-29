---
title: "Applet Basics, Architecture, and Skeleton"
description: "How Java applets run in a sandboxed viewer, their five life-cycle methods, and a complete applet skeleton with its HTML tag."
---

An **applet** is a Java program embedded in an HTML page and executed inside a Java-enabled browser or the `appletviewer` command-line tool. Unlike a standalone [Java application program structure](../../unit-1/java-buzzwords-bytecode-and-program-structure/), an applet has no `main()` method and extends `java.applet.Applet`.

Because applets load over a network, the runtime confines them to a strict **security sandbox** that blocks local disk access, forbids running native commands, and restricts network connections to the originating server. Java applets were deprecated in JDK 9 and marked for removal in JDK 17 after modern browsers removed plugin support, though the architecture remains foundational for understanding lifecycle-driven GUIs.

## Applet life cycle and skeleton

Every applet follows a container-managed execution cycle controlled by the browser or `appletviewer` rather than the programmer.

```mermaid
flowchart LR
    I["init()"] --> S["start()"]
    S --> P["paint(Graphics g)"]
    P -->|"Leave page"| T["stop()"]
    T -->|"Return to page"| S
    T -->|"Close viewer"| D["destroy()"]
```

- **`init()`:** Runs once when the applet loads to initialize fields, set colors, and register listeners for [delegation event handling](../delegation-event-model-and-adapters/).
- **`start()`:** Runs immediately after `init()` and each time the user returns to the page to start or resume execution.
- **`paint(Graphics g)`:** Inherited from `java.awt.Component` and invoked whenever the display must redraw text, shapes, or images on the `Graphics` surface.
- **`stop()`:** Runs when the user navigates away or minimizes the window so the applet can pause background work.
- **`destroy()`:** Runs once before unloading the applet from memory to release system resources permanently.

## Simple applet and HTML tag

The skeleton below draws a banner and a framed label using `Graphics`, paired with an HTML `<applet>` tag specifying the `code` class file, `width`, and `height` attributes (with an optional `codebase` directory).

```java title="WelcomeApplet.java"
import java.applet.Applet;
import java.awt.Color;
import java.awt.Graphics;

public class WelcomeApplet extends Applet {
    private String message;

    @Override
    public void init() {
        setBackground(Color.WHITE);
        message = "Java Applet Running";
    }

    @Override
    public void start() { }

    @Override
    public void paint(Graphics g) {
        g.setColor(Color.BLUE);
        g.drawRect(20, 20, 260, 80);
        g.drawString(message, 60, 65);
    }

    @Override
    public void stop() { }

    @Override
    public void destroy() { }
}
```

```html title="welcome.html"
<applet code="WelcomeApplet.class" width="300" height="120">
</applet>
```

:::caution[Common mistake]
Do not confuse `init()` with `start()`, and never call `paint(g)` directly. The viewer calls `init()` once per load, calls `start()` and `stop()` on every page visit, and invokes `paint()` automatically or after `repaint()`.
:::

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
