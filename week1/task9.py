width = float(input("Введи сторону 1: "))
height = float(input("Введи сторону 2: "))

if width <= 0 or height <= 0:
    print("Ошибка: стороны должны быть больше нуля")
else:
    area = width * height
    perimeter = 2 * (width + height)

    print(f"Площадь: {round(area, 2)}, периметр: {round(perimeter, 2)}")