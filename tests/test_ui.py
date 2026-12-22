import unittest
from types import SimpleNamespace
from calculator.ui import Window


class Interface(unittest.TestCase):
    def setUp(self):
        self.app = Window()
        self.app.withdraw()
        self.addCleanup(self.app.destroy)

    def click(self, *keys):
        for key in keys:
            self.app.buttons[key].invoke()
        return self.app.line.get()

    def test_memory(self):
        self.click("7", "M+", "2", "M-")
        self.assertEqual(self.click("MR", "="), "5")
        self.assertEqual(self.click("MC", "MR", "="), "0")

    def test_history(self):
        self.assertEqual(self.click("sin", "3", "0", ")", "="), "0.5")
        self.assertEqual(self.app.history.get(0), "sin(30) = 0.5")
        self.app.restore(SimpleNamespace(y=0))
        self.assertEqual(self.app.line.get(), "sin(30)")

    def test_recovery(self):
        self.click("1", "÷", "0", "=")
        self.assertIn("ноль", self.app.status.get())
        self.assertEqual(self.click("2", "+", "3", "="), "5")

    def test_keyboard(self):
        for c in "1,5*4":
            self.app.key(SimpleNamespace(keysym=c, char=c))
        self.app.key(SimpleNamespace(keysym="Return", char=""))
        self.assertEqual(self.app.line.get(), "6")

    def test_edit(self):
        self.assertEqual(self.click("1", "2", "⌫", "3"), "13")
        self.assertEqual(self.click("C"), "")

    def test_chain(self):
        self.assertEqual(self.click("2", "+", "3", "=", "×", "4", "="), "20")
