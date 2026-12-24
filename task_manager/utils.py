def read_int(prompt):
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Ошибка: введите целое число")

def read_float(prompt):
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("Ошибка: введите число")