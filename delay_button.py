"""Reusable PyQt6 hold-to-confirm button. Connect committed, not clicked."""
import time
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QKeyEvent, QPainter, QColor
from PyQt6.QtWidgets import QPushButton


class DelayButton(QPushButton):
    committed = pyqtSignal()

    def __init__(self, text, parent=None, delay_ms=500, color=None):
        super().__init__(text, parent)
        self.color = color
        self.delay_ms = max(1, int(delay_ms))
        self._hold_key = None
        self.started = None
        self.fired = False
        self.timer = QTimer(self)
        self.timer.setInterval(20)
        self.timer.timeout.connect(self.tick)
        self.pressed.connect(self.begin)
        self.released.connect(self.cancel)
        self.setMinimumHeight(38)
        self.setToolTip(f'Przytrzymaj {self.delay_ms / 1000:g} s. Puszczenie anuluje.')

    @property
    def color(self):
        """Return a copy of the progress overlay color."""
        return QColor(self._color)

    @color.setter
    def color(self, value):
        if value is None:
            color = QColor(50, 190, 150, 100)
        elif isinstance(value, QColor):
            color = QColor(value)
        elif isinstance(value, str):
            color = QColor(value)
            if color.isValid() and not (value.startswith("#") and len(value) == 9) and color.alpha() == 255:
                color.setAlpha(100)
        elif isinstance(value, tuple):
            if len(value) not in (3, 4) or any(
                type(c) is not int or not 0 <= c <= 255 for c in value
            ):
                raise ValueError("Expected 3 or 4 integer channels in range 0..255")
            color = QColor(*value) if len(value) == 4 else QColor(*value, 100)
        else:
            raise TypeError("Expected a color string, RGB/RGBA tuple, QColor or None")
        if not color.isValid():
            raise ValueError(f"Invalid progress color: {value!r}")
        self._color = color
        self.update()

    def begin(self):
        self.started = time.monotonic()
        self.fired = False
        self.timer.start()

    def cancel(self):
        self.timer.stop()
        self.started = None
        self.update()

    def tick(self):
        if not self.isEnabled() or not self.isDown():
            self.cancel()
            return
        if self.started is not None and (time.monotonic() - self.started) * 1000 >= self.delay_ms:
            self.cancel()
            self.fired = True
            self.committed.emit()
        self.update()

    def leaveEvent(self, event):
        self.cancel()
        super().leaveEvent(event)

    def focusOutEvent(self, event):
        self._hold_key = None
        self.cancel()
        super().focusOutEvent(event)

    def changeEvent(self, event):
        if event.type() == event.Type.EnabledChange and not self.isEnabled():
            self._hold_key = None
            self.cancel()
        super().changeEvent(event)

    def _handle_hold_key(self, event, pressed):
        key = event.key()
        if key not in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
            return False

        # Consume repeats too, so Enter never falls through to a dialog default.
        event.accept()
        if event.isAutoRepeat():
            return True

        # Use Qt's native Space handling to preserve button signals and visuals.
        space = QKeyEvent(event.type(), Qt.Key.Key_Space, Qt.KeyboardModifier.NoModifier)
        if pressed:
            if self._hold_key is None and not self.isDown():
                self._hold_key = key
                super().keyPressEvent(space)
        elif self._hold_key == key:
            self._hold_key = None
            super().keyReleaseEvent(space)
        return True

    def keyPressEvent(self, event):
        if self._handle_hold_key(event, True):
            return
        if event.isAutoRepeat():
            event.ignore()
            return
        super().keyPressEvent(event)

    def keyReleaseEvent(self, event):
        if self._handle_hold_key(event, False):
            return
        if event.isAutoRepeat():
            event.ignore()
            return
        super().keyReleaseEvent(event)

    def paintEvent(self, event):
        super().paintEvent(event)
        if self.started is not None:
            painter = QPainter(self)
            fraction = min(1., (time.monotonic() - self.started) * 1000 / self.delay_ms)
            painter.fillRect(0, 0, int(self.width() * fraction), self.height(), self._color)

