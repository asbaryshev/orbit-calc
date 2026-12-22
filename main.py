import sys
from calculator.ui import Window


def main():
    window = Window()
    if "--self-test" in sys.argv:
        window.withdraw()
        for key in ["sin", "3", "0", ")", "+", "2", "^", "3", "="]:
            window.buttons[key].invoke()
        value = window.line.get()
        window.destroy()
        if value != "8.5":
            raise RuntimeError(value)
        print("sin(30)+2^3 =", value)
    else:
        window.mainloop()


if __name__ == "__main__":
    main()
