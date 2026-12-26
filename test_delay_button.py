import os
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QEvent
from PyQt6.QtGui import QKeyEvent
from PyQt6.QtWidgets import QDialog, QPushButton, QWidget
from PyQt6.QtTest import QSignalSpy, QTest
from delay_button import DelayButton

app = QApplication.instance() or QApplication([])


class ButtonTests(unittest.TestCase):
    def test_colors(self):
        b = DelayButton("Test", None, 500)
        for value, expected in [
            ("red", (255, 0, 0, 100)),
            ("#ff8800", (255, 136, 0, 100)),
            ((1, 2, 3), (1, 2, 3, 100)),
            ((1, 2, 3, 0), (1, 2, 3, 0)),
            ("#80ff8800", (255, 136, 0, 128)),
            (QColor("blue"), (0, 0, 255, 255)),
            (None, (50, 190, 150, 100)),
        ]:
            b.color = value
            self.assertEqual(b.color.getRgb(), expected)

    def test_invalid(self):
        b = DelayButton("Test", color="red")
        for value in ["oops", (-1, 2, 3), (1, 2), 42, QColor()]:
            with self.assertRaises((ValueError, TypeError)):
                b.color = value
            self.assertEqual(b.color.red(), 255)

    @patch("delay_button.time.monotonic")
    def test_hold(self, clock):
        b = DelayButton("Test", color=(255, 0, 0, 255))
        spy = QSignalSpy(b.committed)
        clock.return_value = 0
        b.click()
        self.assertIsNone(b.started)
        b.setDown(True)
        b.begin()
        clock.return_value = 0.25
        b.tick()
        self.assertEqual(len(spy), 0)
        self.assertEqual(b.grab().toImage().pixelColor(12, 12), QColor("red"))
        b.color = "#ff0000ff"
        self.assertEqual(b.grab().toImage().pixelColor(12, 12), QColor("blue"))
        clock.return_value = 0.5
        b.tick()
        b.tick()
        self.assertEqual(len(spy), 1)

    def test_keyboard(self):
        for window in (QWidget(), QDialog()):
            b = DelayButton("Hold", window, delay_ms=60)
            other = QPushButton("Default", window)
            other.move(0, 60)
            window.resize(180, 110)
            if isinstance(window, QDialog):
                b.setAutoDefault(False)
                other.setDefault(True)
            default_clicks = QSignalSpy(other.clicked)
            window.show()
            b.setFocus()
            QTest.qWait(30)
            self.assertTrue(b.hasFocus())
            for key in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
                with self.subTest(window=type(window), key=key):
                    spy = QSignalSpy(b.committed)
                    QTest.keyClick(b, key)
                    self.assertFalse(b.timer.isActive())
                    self.assertEqual(len(spy), 0)
                    QTest.keyPress(b, key)
                    for kind in (QEvent.Type.KeyRelease, QEvent.Type.KeyPress):
                        app.sendEvent(b, QKeyEvent(kind, key, Qt.KeyboardModifier.NoModifier, "", True))
                    self.assertTrue(b.isDown())
                    self.assertTrue(spy.wait(500))
                    QTest.qWait(90)
                    QTest.keyRelease(b, key)
                    self.assertFalse(b.isDown())
                    self.assertEqual(len(spy), 1)
                    self.assertEqual(len(default_clicks), 0)
            window.close()

    def test_dialog_default_and_cancel(self):
        dialog = QDialog()
        b = DelayButton("Confirm", dialog, 60)
        b.setDefault(True)
        other = QPushButton("Other", dialog)
        other.move(0, 50)
        dialog.resize(180, 100)
        dialog.show()
        b.setFocus()
        QTest.qWait(30)
        spy = QSignalSpy(b.committed)
        for key in (Qt.Key.Key_Enter, Qt.Key.Key_Return):
            QTest.keyPress(b, key)
            other.setFocus()
            QTest.keyRelease(other, key)
            QTest.qWait(90)
            self.assertEqual(len(spy), 0)
            b.setFocus()
            QTest.keyPress(b, key)
            b.setEnabled(False)
            QTest.keyRelease(other, key)
            b.setEnabled(True)
            b.setFocus()
            self.assertFalse(b.timer.isActive())
            QTest.keyPress(b, key)
            self.assertTrue(spy.wait(500))
            QTest.keyRelease(b, key)
            self.assertEqual(len(spy), 1)
            spy = QSignalSpy(b.committed)
        dialog.close()
