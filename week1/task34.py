def read_float(prompt):
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("Ошибка: введите число")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

a = read_float("Первое число: ")
b = read_float("Второе число: ")
operation = input("Операция: ")

if operation == "+":
    print(add(a, b))
elif operation == "-":
    print(subtract(a, b))
elif operation == "*":
    print(multiply(a, b))
elif operation == "/":
    try:
        result = divide(a, b)
    except ZeroDivisionError:
        print("Ошибка: деление на ноль")
    else:
        print(result)
else:
    print("Операция неизвестна")