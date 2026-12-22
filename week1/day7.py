try:
    number = int(input("Число: "))
    print(number * 2)
except ValueError:
    print("Это не число")

try:
    result = 10 / int(input("Делитель: "))
except ValueError:
    print("Введите целое число")
except ZeroDivisionError:
    print("На ноль делить нельзя")

try:
    value = int(text)
except ValueError:
    print("Ошибка")
else:
    print("Успех", value)
finally:
    print("Выполняется всегда")

try:
    int("abc")
except ValueError as error:
    print(f"Что случилось: {error}")

while True:
    try:
        age = int(input("Возраст: "))
        break
    except ValueError:
        print("Введите целое число")

def set_age(age):
    if age < 0:
        raise ValueError("Возраст не может быть отрицательным")
    return age