n = int(input("Введите количество чисел: "))

if n >= 1:
    a = 1
    b = 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
else:
    print("Число должно быть больше нуля")