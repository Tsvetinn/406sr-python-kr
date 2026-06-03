from models import Calculator

def print_header():
    print("=" * 45)
    print("        КАЛКУЛАТОР")
    print("=" * 45)

def print_menu():
    print("\n  Изберете операция:")
    print("  [1]  Събиране       (+)")
    print("  [2]  Изваждане      (-)")
    print("  [3]  Умножение      (*)")
    print("  [4]  Деление        (/)")
    print("  [5]  Степенуване    (^)")
    print("  [6]  Процент        (%)")
    print("  [7]  Виж история")
    print("  [8]  Изчисти история")
    print("  [0]  Изход")
    print("-" * 45)

def get_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print(" Моля въведете валидно число.")

def run_operation(calc, choice):
    if choice in [1, 2, 3, 4, 5, 6]:
        print()
        a = get_number("  Първо число  : ")

        if choice == 6:
            b = get_number("  Процент (%)  : ")
        elif choice == 5:
            b = get_number("  Степен       : ")
        else:
            b = get_number("  Второ число  : ")

        print()

        if choice == 1:
            result = calc.collect(a, b)
            operation = "Събиране"
        elif choice == 2:
            result = calc.subtract(a, b)
            operation = "Изваждане"
        elif choice == 3:
            result = calc.multiply(a, b)
            operation = "Умножение"
        elif choice == 4:
            result = calc.divide(a, b)
            operation = "Деление"
        elif choice == 5:
            result = calc.power(a, b)
            operation = "Степенуване"
        elif choice == 6:
            result = calc.percent(a, b)
            operation = "Процент"

        if result is not None:
            print(f"  ► {operation}: РЕЗУЛТАТ = {result}")

    elif choice == 7:
        calc.show_history()
    elif choice == 8:
        calc.clear_history()

def main():
    calc = Calculator()

    print_header()
    print("\n  Добре дошли! Калкулаторът е готов.")

    while True:
        print_menu()

        try:
            choice = int(input("  Вашият избор: "))
        except ValueError:
            print("  [!] Моля въведете число от менюто.")
            continue

        if choice == 0:
            print("\n" + "=" * 45)
            print("  Довиждане! Благодарим за използването.")

            if calc.history:
                print(f"  Направени операции: {len(calc.history)}")
                calc.show_history()

            print("=" * 45)
            break
        elif 1 <= choice <= 8:
            run_operation(calc, choice)
        else:
            print("  [!] Невалиден избор. Изберете между 0 и 8.")

if __name__ == "__main__":
    main()
