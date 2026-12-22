import random

def read_guess(prompt):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число")
        else:
            if 1 <= number <= 100:
                return number
            print("Число должно быть от 1 до 100")


secret = random.randint(1, 100)
attempts = 0

while True:
    number = read_guess("Ваше число: ")
    attempts += 1

    if number < secret:
        print("Загаданное число больше")
    elif number > secret:
        print("Загаданное число меньше")
    else:
        print(f"Ты угадал! Попыток: {attempts}")
        break