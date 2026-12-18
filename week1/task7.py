num1 = int(input("Введите первое число: "))
num2 = int(input("Введите второе число: "))
num3 = int(input("Введите третье число: "))

largest = num1
if num2 > largest:
    largest = num2
if num3 > largest:
    largest = num3

print(f"Максимальное число: {largest}")