"""Окно Orbit Calc. Все кнопки работают через единый обработчик."""
import tkinter as tk
from calculator.evaluator import evaluate
from calculator.operations.memory import Memory

ROWS = [
    "MC MR M+ M- C",
    "sin cos sqrt floor ceil",
    "( ) ^ % ⌫",
    "7 8 9 ÷ ×",
    "4 5 6 - +",
    "1 2 3 0 .",
]


class Window(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Orbit Calc")
        self.configure(bg="#182338", padx=16, pady=14)
        self.memory = Memory()
        self.status = tk.StringVar()
        self.line = tk.StringVar()
        self.done = False
        self.refresh()
        for col in range(5):
            self.columnconfigure(col, weight=1, uniform="pad")
        self.label(self.status, 0, "#8de1cb")
        entry = tk.Entry(self, textvariable=self.line, justify="right",
                         width=21, font=("Helvetica", 26), state="readonly",
                         readonlybackground="#fafbfd", fg="#17223a")
        entry.grid(row=1, columnspan=5, sticky="ew", pady=(6, 12))
        self.buttons = {}
        for i, row in enumerate(ROWS, 2):
            for j, key in enumerate(row.split()):
                self.button(key, i, j)
        self.button("=", 8, 0, 5)
        self.history = tk.Listbox(self, height=4, width=32, borderwidth=0,
                                  bg="#24334d", fg="white", font=("Helvetica", 15))
        self.history.grid(row=9, columnspan=5, sticky="ew", pady=(12, 0))
        self.history.bind("<Double-Button-1>", self.restore)
        self.bind("<Key>", self.key)

    def label(self, variable, row, color):
        tk.Label(self, textvariable=variable, bg="#182338", fg=color,
                 anchor="w", font=("Helvetica", 14)).grid(
                     row=row, columnspan=5, sticky="ew")

    def refresh(self):
        self.status.set(f"ORBIT     DEG       M = {self.memory.value}")

    def button(self, key, row, col, span=1):
        b = tk.Button(self, text=key, width=4, font=("Helvetica", 16),
                      fg="#00685d" if row <= 3 or key == "=" else "#17223a",
                      command=lambda: self.press(key))
        b.grid(row=row, column=col, columnspan=span, sticky="ew", pady=2)
        self.buttons[key] = b

    def key(self, event):
        token = {"Return": "=", "KP_Enter": "=", "BackSpace": "⌫",
                 "Escape": "C"}.get(event.keysym, event.char)
        token = {"*": "×", "/": "÷", ",": "."}.get(token, token)
        if token in self.buttons:
            self.press(token)
            return "break"

    def restore(self, event):
        if self.history.size():
            self.line.set(self.history.get(self.history.nearest(event.y)).split(" = ")[0])
            self.done = False
            self.refresh()

    def press(self, key):
        self.refresh()
        text = self.line.get()
        try:
            if key == "MC":
                self.memory.clear()
                self.refresh()
                return
            if key in ("M+", "M-"):
                value = evaluate(text)
                self.memory.change(value if key == "M+" else -value)
                self.refresh()
                self.done = True
                return
            if key == "=":
                result = evaluate(text)
                self.history.insert(0, f"{text} = {result}")
                self.history.delete(30, "end")
                self.line.set(str(result))
                self.done = True
                return
            if key == "C":
                text = ""
            elif key == "⌫":
                text = text[:-1]
            else:
                if self.done and key not in ("+", "-", "×", "÷", "%", "^"):
                    text = ""
                if key == "MR":
                    key = f"({self.memory.value})"
                elif key.isalpha():
                    key += "("
                text += key
            self.line.set(text)
            self.done = False
        except (ValueError, ArithmeticError, RecursionError) as error:
            self.status.set(str(error)[:42])
            self.done = True
