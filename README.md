# PyQt6 DelayButton

> **I support people with a wide range of disabilities, including invisible disabilities.**
> Accessibility is a priority for me. If this button creates a barrier for you,
> I’d love to hear what would make it easier to use. You’re welcome to open
> an [issue](https://github.com/Krzysiu/pyqt6-delay-button/issues)
> without sharing any medical details.

**Hold to confirm. Release early to cancel.** A PyQt6 alternative to endless
“Are you sure?” dialogs.

Hold the button until the progress overlay reaches the end. Releasing early,
moving the pointer outside the button or losing focus cancels the hold.

No additional windows. No extra clicks. Just hold.

## 🎬 See it in action!

https://github.com/user-attachments/assets/578ae0f5-b5e3-4872-9072-fc559d6cd574

## Features

- Configurable hold duration.
- Customizable progress overlay color and opacity.
- Mouse and keyboard support.
- Automatic cancellation on early release or focus loss.
- Protection against repeated keyboard activation.
- Standard QPushButton styling support.
- Single-file implementation.
- No dependencies beyond PyQt6.

## ♿ Accessibility

For some people with limited dexterity, chronic pain or fatigue, holding
one button in place can be easier than moving the pointer to a new dialog
and selecting another button.

For people who find it difficult to follow changes in focus, keeping the
action in the same window can also make it easier to stay oriented.

- **Mouse** — Hold the left mouse button over the control.
- **Keyboard** — Tab to the button and hold **Enter**, **Numpad Enter**
  or **Space**. Release early to cancel.
- **Timing** — Adjust `delay_ms` to accommodate different motor abilities
  and individual preferences.
- **Low vision** — Choose a progress color and opacity that keep the
  button label legible throughout the hold.

Sustained pressure can itself be a barrier. If you use DelayButton in
your application, consider letting users adjust the hold time or choose
an alternative confirmation method that requires no sustained press.

**Accessibility needs vary from person to person. Feedback from people
with disabilities is especially welcome.**

## Requirements

- Python 3.9+
- PyQt6 6.0+

## Installation

### Using pip

Install directly from GitHub:

```sh
python -m pip install git+https://github.com/Krzysiu/pyqt6-delay-button.git
```

This installation method requires Git.

### Manual installation (single file)

Prefer to keep things simple?

1. Visit the [Releases](https://github.com/Krzysiu/pyqt6-delay-button/releases) page.
2. Download `delay_button.py` or extract it from the source code ZIP archive.
3. Place it in your project's directory.
4. Import it as usual:

```python
from delay_button import DelayButton
```

That's it! No additional dependencies beyond PyQt6.

If you don't have PyQt6 installed yet:

```sh
python -m pip install PyQt6
```

### From source

Clone the repository and install it locally:

```sh
git clone https://github.com/Krzysiu/pyqt6-delay-button.git
cd pyqt6-delay-button
python -m pip install .
```

## Quick start

```python
from PyQt6.QtWidgets import QApplication
from delay_button import DelayButton

app = QApplication([])

button = DelayButton(
    "Hold to confirm",
    delay_ms=1000,
    color="#e53935"
)

button.setToolTip("Hold for one second to confirm")
button.committed.connect(lambda: print("Confirmed!"))
button.resize(240, 44)
button.show()

app.exec()
```

## Usage

```python
DelayButton(text, parent=None, delay_ms=500, color=None)
```

| Parameter | Default | Description |
|-----------|---------|-------------|
| `text` | Required | Button label |
| `parent` | `None` | Parent widget |
| `delay_ms` | `500` | Required hold duration in milliseconds |
| `color` | `None` | Progress overlay color |

DelayButton inherits from `QPushButton`, so you can use familiar Qt
methods, layouts and stylesheets.

```python
button = DelayButton("Delete", delay_ms=750, color="#ff4444")

button.setStyleSheet("""
    QPushButton {
        background-color: #802339;
        color: white;
        font-size: 18px;
        font-weight: bold;
        padding: 10px;
    }
""")
```

## Signals

> [!IMPORTANT]
> Connect your action to `committed`, not `clicked`.
> The inherited `clicked` signal can fire even when the button is
> released before the required hold duration.

```python
button.committed.connect(lambda: print("Action confirmed!"))
```

The `committed` signal is emitted exactly once per successful continuous
hold. There is no need to release the button to trigger the action.

Holding the button longer will not repeatedly execute the action.

## Mouse and keyboard behavior

| Input | Result |
|-------|--------|
| Short mouse click | Cancel |
| Hold left mouse button | Confirm |
| Short Enter press | Cancel |
| Hold Enter | Confirm |
| Hold Numpad Enter | Confirm |
| Short Space press | Cancel |
| Hold Space | Confirm |
| Move pointer outside the button | Cancel |
| Lose focus | Cancel |

## Color and opacity

The `color` constructor parameter accepts the same values as the
writable `button.color` property.

```python
from PyQt6.QtGui import QColor

button.color = "tomato"            # Qt color name
button.color = "#ff8800"           # RGB hex
button.color = (255, 136, 0)       # RGB
button.color = (255, 136, 0, 128)  # RGBA, alpha last
button.color = "#80ff8800"         # Qt hex, alpha first
button.color = QColor(255, 136, 0, 128)
button.color = None                # Restore default color
```

The default progress overlay color is `(50, 190, 150, 100)`.

RGB and opaque named colors use an alpha value of 100 out of 255.
A `QColor`, RGBA tuple or `#AARRGGBB` string preserves explicit opacity.

The overlay covers the button label too, so fully opaque colors
can hide the text.

Reading the property returns a copy of the `QColor` object.
Assign it back after editing.

```python
color = button.color
color.setAlpha(150)
button.color = color
```

## Tooltip

The default tooltip is in Polish for backward compatibility.
You can easily replace it or disable it entirely.

```python
button.setToolTip("Hold to confirm")
```

```python
button.setToolTip("")
```

## Tests

Run the following command from the repository root:

```sh
python -m unittest -v
```

## Feedback and contributions

Bug reports, feature requests and pull requests are welcome!

If you have an idea that could make this component more accessible,
please [open an issue](https://github.com/Krzysiu/pyqt6-delay-button/issues).

You don't need to be a developer to contribute valuable feedback.

# ☕ Support the effort

Built to save your time and sanity. If it worked, you can say "thanks" by buying me a coffee!

[!["Buy Me A Coffee"](https://www.buymeacoffee.com/assets/img/custom_images/orange_img.png)](https://www.buymeacoffee.com/krzysiunet)
