numbers = input("Числа через пробел: ").split()

if numbers:
    values = []
    for item in numbers:
        values.append(float(item))

    total = 0
    smallest = values[0]
    largest = values[0]

    for value in values:
        total += value
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value

    average = total / len(values)

    print(f"Сумма: {total}")
    print(f"Среднее: {round(average, 2)}")
    print(f"Минимум: {smallest}")
    print(f"Максимум: {largest}")
else:
    print("Ошибка: вы ничего не ввели")