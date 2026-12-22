def read_int(prompt):
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Ошибка: введите целое число")

a = read_int("Делимое: ")
b = read_int("Делитель: ")

try:
    result = a / b
except ZeroDivisionError:
    print("Ошибка: деление на ноль")
else:
    print(round(result, 2))