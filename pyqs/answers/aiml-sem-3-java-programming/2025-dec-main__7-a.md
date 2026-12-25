The calculator extends AWT `Frame` to create a top-level window, displays input and results in a `TextField`, arranges the keypad with `GridLayout`, and processes button clicks through `ActionListener`.

```java
import java.awt.BorderLayout;
import java.awt.Button;
import java.awt.Frame;
import java.awt.GridLayout;
import java.awt.Panel;
import java.awt.TextField;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;

public class CalculatorApp extends Frame implements ActionListener {
    private final TextField display = new TextField("0");
    private double firstOperand = 0;
    private String pendingOperator = "";
    private boolean startNewInput = true;

    public CalculatorApp() {
        super("GridLayout Calculator");
        setLayout(new BorderLayout(6, 6));

        display.setEditable(false);
        add(display, BorderLayout.NORTH);

        Panel buttonPanel = new Panel(new GridLayout(4, 3, 5, 5));
        String[] labels = {
            "0", "1", "2",
            "3", "4", "5",
            "+", "-", "*",
            "/", "=", "C"
        };

        for (String label : labels) {
            Button btn = new Button(label);
            btn.addActionListener(this);
            buttonPanel.add(btn);
        }
        add(buttonPanel, BorderLayout.CENTER);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });

        setSize(280, 320);
        setVisible(true);
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        String cmd = e.getActionCommand();

        if (display.getText().startsWith("Error") && !cmd.equals("C")) {
            display.setText("0");
            firstOperand = 0;
            pendingOperator = "";
            startNewInput = true;
        }

        if (cmd.charAt(0) >= '0' && cmd.charAt(0) <= '5') {
            if (startNewInput || display.getText().equals("0")) {
                display.setText(cmd);
                startNewInput = false;
            } else {
                display.setText(display.getText() + cmd);
            }
        } else if (cmd.equals("C")) {
            display.setText("0");
            firstOperand = 0;
            pendingOperator = "";
            startNewInput = true;
        } else if (cmd.equals("=")) {
            if (!pendingOperator.isEmpty()) {
                double secondOperand = Double.parseDouble(display.getText());
                calculateResult(secondOperand);
                pendingOperator = "";
                startNewInput = true;
            }
        } else {
            firstOperand = Double.parseDouble(display.getText());
            pendingOperator = cmd;
            startNewInput = true;
        }
    }

    private void calculateResult(double secondOperand) {
        double result;
        switch (pendingOperator) {
            case "+":
                result = firstOperand + secondOperand;
                break;
            case "-":
                result = firstOperand - secondOperand;
                break;
            case "*":
                result = firstOperand * secondOperand;
                break;
            case "/":
                if (secondOperand == 0) {
                    display.setText("Error: Divide by 0");
                    return;
                }
                result = firstOperand / secondOperand;
                break;
            default:
                return;
        }
        display.setText(String.valueOf(result));
    }

    public static void main(String[] args) {
        new CalculatorApp();
    }
}
```

**Frame and display setup.** The constructor sets `BorderLayout` on the `Frame` and places a non-editable `TextField` in `BorderLayout.NORTH` so users cannot type invalid characters directly. A `WindowAdapter` anonymous inner class overrides `windowClosing` to call `dispose()` when the close button is clicked.

**GridLayout keypad.** A `Panel` configured with `new GridLayout(4, 3, 5, 5)` sits in `BorderLayout.CENTER`. It arranges twelve equally sized cells—digits `0` through `5`, the four operators (`+`, `-`, `*`, `/`), equals (`=`), and clear (`C`)—with five-pixel horizontal and vertical gaps.

**Event listener registration.** Every `Button` registers `this` via `addActionListener(this)` under the Delegation Event Model. When clicked, the button fires an `ActionEvent` carrying its label to `actionPerformed(ActionEvent e)`.

**Execution trace.** Suppose the user clicks `4`, `*`, `5`, and `=`. Clicking `4` writes `"4"` into `display` and clears `startNewInput`. Clicking `*` parses `firstOperand` as `4.0`, stores `"*"` in `pendingOperator`, and sets `startNewInput` to `true`. Clicking `5` replaces the text with `"5"`. Clicking `=` reads `secondOperand` as `5.0`, calls `calculateResult`, multiplies the two values, and updates `display` to `"20.0"`. Dividing by `0` shows `"Error: Divide by 0"` instead of throwing an exception or displaying `Infinity`.

**Conclusion.** Nesting a `GridLayout` panel inside a `BorderLayout` frame keeps the output field full-width while scaling all twelve calculator buttons uniformly when the window resizes.
