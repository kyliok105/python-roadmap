def stats(numbers):
    if not numbers:
        return None

    total = 0
    smallest = numbers[0]
    largest = numbers[0]

    for value in numbers:
        total += value
        if value < smallest:
            smallest = value
        if value > largest:
            largest = value

    return total, total / len(numbers), smallest, largest


parts = input("Введите числа через пробел: ").split()
values = []
for part in parts:
    values.append(float(part))

result = stats(values)
if result is None:
    print("Ошибка: вы ничего не ввели")
else:
    total, average, smallest, largest = result
    print(f"Сумма: {round(total, 2)}")
    print(f"Среднее: {round(average, 2)}")
    print(f"Минимум: {round(smallest, 2)}")
    print(f"Максимум: {round(largest, 2)}")