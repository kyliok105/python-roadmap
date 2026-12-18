num = int(input("Введите целое положительное число: "))

if num > 0:
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    print(total)
else:
    print("Число должно быть больше нуля")

