**Importance of Layout Managers**

Hardcoding pixel coordinates with `setBounds()` breaks a GUI whenever a user resizes the window, switches screen resolution, or runs on an OS with different font metrics and native borders. **Layout managers** solve this by querying each child's preferred and minimum sizes at runtime and recalculating positions automatically on resize, ensuring portable alignment without manual coordinate math.

**Layout Managers Used in Swing Development**

Swing (`javax.swing`) supports the standard `java.awt` layout managers alongside Swing-specific managers in `javax.swing`:

- **`FlowLayout`:** Arranges components left-to-right in wrapping rows, honoring each child's preferred size and alignment (`LEFT`, `CENTER`, `RIGHT`); default for `JPanel`.
- **`BorderLayout`:** Divides a container into five regions (`NORTH`, `SOUTH`, `EAST`, `WEST`, `CENTER`), holding one component per region while `CENTER` stretches to fill remaining space; default for `JFrame` and `JDialog` content panes.
- **`GridLayout`:** Arranges components in a uniform `rows` by `cols` matrix where every cell has identical width and height regardless of preferred size.
- **`CardLayout`:** Stacks panels in one region so only one card shows at a time, switching via `show()`, `next()`, or `previous()`.
- **`GridBagLayout`:** Places components on a flexible grid using `GridBagConstraints`, allowing cells to span multiple rows or columns and expand unevenly via weights.
- **`BoxLayout`:** A Swing manager that aligns widgets along one axis (`X_AXIS` or `Y_AXIS`) without wrapping lines.
- **`GroupLayout` and `SpringLayout`:** `GroupLayout` arranges widgets hierarchically along horizontal and vertical axes (common in GUI builders), while `SpringLayout` binds explicit edge-to-edge distance constraints between components.
- **`OverlayLayout`:** Stacks components along the z-axis directly on top of one another using alignment points.

**Combining Layouts**

Real Swing windows typically nest containers: a `JFrame` keeps `BorderLayout` for overall structure while placing a `JPanel` with `FlowLayout` in `NORTH` for toolbar controls. Choosing the right manager keeps Swing interfaces adaptable across screen sizes and platforms.
