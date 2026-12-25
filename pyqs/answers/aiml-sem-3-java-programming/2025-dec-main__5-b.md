The following Swing program builds a `JFrame` containing a `JMenuBar` with a `File` menu (`New`, `Open`, and `Exit` items). Selecting any item displays a corresponding message using `JOptionPane.showMessageDialog` and updates a status label.

```java
import java.awt.BorderLayout;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JMenu;
import javax.swing.JMenuBar;
import javax.swing.JMenuItem;
import javax.swing.JOptionPane;
import javax.swing.SwingConstants;
import javax.swing.SwingUtilities;

public class FileMenuDemo extends JFrame implements ActionListener {
    private final JMenuItem newItem;
    private final JMenuItem openItem;
    private final JMenuItem exitItem;
    private final JLabel statusLabel;

    public FileMenuDemo() {
        super("Menu Bar Demo");
        setLayout(new BorderLayout());

        JMenuBar menuBar = new JMenuBar();
        JMenu fileMenu = new JMenu("File");

        newItem = new JMenuItem("New");
        openItem = new JMenuItem("Open");
        exitItem = new JMenuItem("Exit");

        newItem.addActionListener(this);
        openItem.addActionListener(this);
        exitItem.addActionListener(this);

        fileMenu.add(newItem);
        fileMenu.add(openItem);
        fileMenu.addSeparator();
        fileMenu.add(exitItem);
        menuBar.add(fileMenu);
        setJMenuBar(menuBar);

        statusLabel = new JLabel("Select an item from the File menu", SwingConstants.CENTER);
        add(statusLabel, BorderLayout.CENTER);

        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setSize(360, 220);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        Object source = e.getSource();
        if (source == newItem) {
            statusLabel.setText("New selected");
            JOptionPane.showMessageDialog(this, "New file created.");
        } else if (source == openItem) {
            statusLabel.setText("Open selected");
            JOptionPane.showMessageDialog(this, "Open file selected.");
        } else if (source == exitItem) {
            statusLabel.setText("Exiting application");
            JOptionPane.showMessageDialog(this, "Exiting application.");
            dispose();
        }
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(FileMenuDemo::new);
    }
}
```

**How the Program Works**

1. **Thread-safe startup:** `main()` calls `SwingUtilities.invokeLater(FileMenuDemo::new)` so every Swing widget is constructed on the Event Dispatch Thread, preventing thread-safety glitches during user-interface initialization.
2. **Frame and menu hierarchy:** Inside the constructor, `JFrame` sets a `BorderLayout` and configures `EXIT_ON_CLOSE` so closing the window terminates the JVM. A `JMenuBar` is created and attached to the frame using `setJMenuBar(menuBar)` rather than `add()`, placing it in the dedicated header area above the content pane. A `JMenu` labeled `"File"` holds three `JMenuItem` objects (`newItem`, `openItem`, `exitItem`), with `fileMenu.addSeparator()` inserting a visual divider before `Exit`.
3. **Listener registration:** Following the Delegation Event Model, each `JMenuItem` acts as an event source. Calling `addActionListener(this)` registers the `FileMenuDemo` instance as the `ActionListener` for all three items, while `statusLabel` is centered inside the frame to reflect the latest selection.
4. **Event handling trace:** Clicking any menu item fires an `ActionEvent` and invokes `actionPerformed(ActionEvent e)`. Comparing `e.getSource()` against each `JMenuItem` reference identifies the selected item:
   - Selecting **New** updates `statusLabel` to `"New selected"` and displays a modal message box `"New file created."` via `JOptionPane.showMessageDialog`.
   - Selecting **Open** updates `statusLabel` to `"Open selected"` and displays `"Open file selected."`.
   - Selecting **Exit** displays `"Exiting application."` and calls `dispose()` to release window resources and end the program.
