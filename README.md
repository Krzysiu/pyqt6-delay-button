# PyQt6 DelayButton

> **I support people with a wide range of disabilities, including invisible disabilities.**
> Accessibility is a priority for me. If this button creates a barrier for you,
> I’d love to hear what would make it easier to use. You’re welcome to open
> an issue without sharing any medical details.

**Hold to confirm. Release early to cancel.** A PyQt6 alternative to “Are you sure?” dialogs.

Hold the button until the progress overlay reaches the end. Releasing early,
moving the pointer outside the button or losing focus cancels the hold.
Connect your action to **committed**. The inherited **clicked** signal can
also fire on a short click.

## See it yourself!
https://github.com/user-attachments/assets/578ae0f5-b5e3-4872-9072-fc559d6cd574


## ♿ Accessibility

For some people with limited dexterity, chronic pain or fatigue, holding
one button in place can be easier than moving the pointer to a new dialog.
For people who find it hard to follow changes in focus, keeping the action
in the same window can also make it easier to stay oriented.

- **Mouse** — Hold the left mouse button over the control.
- **Keyboard** — Tab to the button and hold **Enter**, **Numpad Enter** or **Space**. Release early to cancel. A continuous hold emits `committed` only once.
- **Timing** — Adjust `delay_ms` to change how long users need to hold the button.
- **Low vision** — Choose a progress color and opacity that keep the label legible throughout the hold.

Sustained pressure can itself be a barrier. If you use DelayButton in your app,
consider letting users adjust the hold time or choose a confirmation method
that requires no sustained press.

## Install

From the repository root, run `python -m pip install .`.
For a remote installation, replace OWNER with the GitHub account name
and adjust the repository name if needed.

```sh
python -m pip install git+https://github.com/OWNER/pyqt6-delay-button.git
```

## Example

```python
from PyQt6.QtWidgets import QApplication
from delay_button import DelayButton

app = QApplication([])
button = DelayButton("Hold to confirm", delay_ms=1000, color="#e53935")
button.setToolTip("Hold for one second to confirm")
button.committed.connect(lambda: print("Confirmed"))
button.resize(240, 44)
button.show()
app.exec()
```

## Color and opacity

`DelayButton(text, parent=None, delay_ms=500, color=None)` accepts the
same values as the writable `button.color` property.

```python
button.color = "tomato"            # Qt color name
button.color = "#ff8800"           # RGB hex
button.color = (255, 136, 0)       # RGB
button.color = (255, 136, 0, 128)  # RGBA, alpha last
button.color = "#80ff8800"         # Qt hex, alpha first
button.color = None                # reset to (50, 190, 150, 100)
```

RGB and opaque named colors use alpha 100 out of 255. A PyQt6 QColor,
RGBA tuple or #AARRGGBB string preserves explicit opacity. The overlay
covers the label too, so fully opaque colors can hide the text.
Reading the property returns a QColor copy. Assign it back after editing.

The default tooltip is in Polish for compatibility. Override it with
`setToolTip()` as shown above.

## Tests

Run `python -m unittest -v` in the repository root.

# ☕ Support the effort
Built to save your time and sanity. If it worked, you can say "thanks" by buying me a coffee!

[!["Buy Me A Coffee"](https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/krzysiunet)


https://github.com/user-attachments/assets/0d4faa18-4b4f-43a4-98f1-419eb44e43be

