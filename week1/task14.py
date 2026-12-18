num = int(input("Введите число: "))

if num >= 0:
    result = 1
    for i in range(1, num + 1):
        result *= i
    print(result)
else:
    print("Число не должно быть отрицательным")