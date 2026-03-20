def calculate_squared_division():
    try:
        a = float(input("Введіть число a: "))
        b = float(input("Введіть число b: "))

        result = (a ** 2) / b

        return f"Результат (a^2 / b): {result}"

    except ValueError:

        return "Помилка: ви ввели не число! Використовуйте цифри."

    except ZeroDivisionError:

        return "Помилка: Ділення на нуль неможливе "


# Запуск та перевірка
if __name__ == "__main__":
    print(calculate_squared_division())