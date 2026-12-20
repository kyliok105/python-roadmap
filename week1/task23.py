def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b

x = float(input("Введите первое число: "))
y = float(input("Введите второе число: "))
opp = input("Введите операцию(+, -, *, /): ")

if opp == "+":
    print(add(x, y))
elif opp == "-":
    print(subtract(x, y))
elif opp == "*":
    print(multiply(x, y))
elif opp == "/":
    if divide(x, y) == None:
        print("Ошибка: деление на ноль")
    else:
        print(divide(x, y))
elif opp == "":
    print("Операция неизвестна")
else:
    print("Операция неизвестна")


