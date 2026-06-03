class Calculator:

    def __init__(self):
        self.history = []
        self.last_result = 0

    def collect(self, a, b):
        result = a + b
        self._save_to_history(f"{a} + {b} = {result}")
        self.last_result = result
        return result

    def subtract(self, a, b):
        result = a - b
        self._save_to_history(f"{a} - {b} = {result}")
        self.last_result = result
        return result

    def multiply(self, a, b):
        result = a * b
        self._save_to_history(f"{a} * {b} = {result}")
        self.last_result = result
        return result

    def divide(self, a, b):
        if b == 0:
            print("  [ГРЕШКА] Не може да се дели на нула!")
            return None
        result = round(a / b, 4)
        self._save_to_history(f"{a} / {b} = {result}")
        self.last_result = result
        return result

    def power(self, base, exponent):
        result = base ** exponent
        self._save_to_history(f"{base} ^ {exponent} = {result}")
        self.last_result = result
        return result

    def percent(self, number, percentage):
        result = round((number * percentage) / 100, 4)
        self._save_to_history(f"{percentage}% от {number} = {result}")
        self.last_result = result
        return result

    def _save_to_history(self, entry):
        self.history.append(entry)
        if len(self.history) > 10:
            self.history.pop(0)

    def show_history(self):
        if not self.history:
            print("  Историята е празна.")
            return
        print("\n  ── ИСТОРИЯ НА ОПЕРАЦИИТЕ ──")
        for i, entry in enumerate(self.history, start=1):
            print(f"  {i:>2}. {entry}")
        print()

    def clear_history(self):
        self.history = []
        self.last_result = 0
        print("  Историята е изчистена.")
