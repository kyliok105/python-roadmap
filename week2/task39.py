from utils import read_int, read_float

width = read_float("Ширина: ")
height = read_float("Высота: ")

if width <= 0 or height <= 0:
    print("Ошибка: стороны должны быть больше нуля")
else:
    area = width * height
    perimeter = width * 2 + height * 2
    print(f"Площадь: {round(area, 2)}\nПериметр: {round(perimeter, 2)}")
    quantity = read_int("Сколько штук: ")
    print(f"Общая площадь: {round(area * quantity, 2)}")