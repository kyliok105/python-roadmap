parts = input("Введите числа через пробел: ").split()

if not parts:
    print("Ошибка: список пуст")
else:
    numbers = []
    for part in parts:
        numbers.append(int(part))
    target = int(input("Введите сумму: "))

    found = False
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                print(numbers[i], numbers[j])
                found = True
                break
        if found:
            break

    if not found:
        print("Пары нет")

