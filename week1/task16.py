import random

attempts = 0
secret = random.randint(1, 100)

while True:
    guess = int(input("Введите число: "))
    attempts += 1

    if guess < secret:
        print("Загаданное число больше")
    elif guess > secret:
        print("Загаданное число меньше")
    else:
        print(f"Ты угадал! Попыток: {attempts}")
        break