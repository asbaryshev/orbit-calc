class Memory:
    def __init__(self):
        self.clear()

    def clear(self):
        self.value = 0

    def change(self, delta):
        self.value = round(self.value + delta, 10)
