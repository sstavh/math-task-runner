import random

def task1():
    try:
        print("\n=== Завдання 1 ===")
        choice = input("Ввести дані з файлу? (y/n): ").strip().lower()

        if choice == 'y':
            filename = input("Введіть назву файлу: ").strip()
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                x = int(lines[0])
                y = int(lines[1])
        else:
            x = int(input("Введіть число X: "))
            y = int(input("Введіть число Y: "))

        result = []

        if x > 100:
            result.append("Число X більше за 100")
        elif y > 100:
            result.append("Число Y більше за 100")

        if x > 8:
            z = 2 + y
        else:
            z = (9 * x) * y

        result.append(f"Результат Z = {z}")

        print("\n".join(result))
        save_result(result)

    except FileNotFoundError:
        print("Файл не знайдено!")
    except ValueError:
        print("Помилка: потрібно вводити числа!")


def task2():
    try:
        print("\n=== Завдання 2 ===")
        choice = input("Ввести дані з файлу? (y/n): ").strip().lower()

        if choice == 'y':
            filename = input("Введіть назву файлу: ").strip()
            with open(filename, 'r', encoding='utf-8') as f:
                n = int(f.readline().strip())
        else:
            n = int(input("Введіть число n: "))

        result = []
        if n > 100:
            result.append("Число n більше ніж 100")

        fakt = 1
        for i in range(1, n + 1):
            fakt *= i

        result.append(f"Факторіал {n} = {fakt}")
        print("\n".join(result))
        save_result(result)
    except FileNotFoundError:
        print("Файл не знайдено!")
    except ValueError:
        print("Помилка: потрібно вводити ціле число!")


def task3():
    try:
        print("\n=== Завдання 3 ===")
        rows, cols = 4, 6
        matrix = [[random.randint(-10, 10) for _ in range(cols)] for _ in range(rows)]

        print("Початкова матриця:")
        for i, row in enumerate(matrix):
            print(f"{i}: {row}")

        sums = [sum(row) for row in matrix]

        print("\nОдновимірний масив сум рядків:")
        print(sums)

        result = ["Матриця:"]
        result.extend([str(row) for row in matrix])
        result.append(f"Суми рядків: {sums}")
        save_result(result)
    except Exception as e:
        print(f"Помилка виконання: {e}")


def save_result(lines):
    with open("result.txt", "a", encoding="utf-8") as f:
        f.write("\n--- Результат виконання ---\n")
        for line in lines:
            f.write(line + "\n")
    print("Результати збережено у 'result.txt'\n")


def main():
    while True:
        print("\n=== Меню ===")
        print("1. Завдання 1 — перевірка чисел і обчислення Z")
        print("2. Завдання 2 — обчислення факторіалу")
        print("3. Завдання 3 — генерація матриці та суми рядків")
        print("4. Вихід")

        choice = input("Ваш вибір: ").strip()

        if choice == '1':
            task1()
        elif choice == '2':
            task2()
        elif choice == '3':
            task3()
        elif choice == '4':
            print("Роботу завершено.")
            break
        else:
            print("Невірний вибір! Спробуйте ще раз.")


if __name__ == "__main__":
    main()
