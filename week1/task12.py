n = int(input("Введите число: "))
total = 0
if n > 0:
    for i in range(n+1):
        total += i
    print(total)
else:
    print("Число должно быть больше 0")