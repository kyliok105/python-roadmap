score = int(input("Введите балл (0-100): "))

if 0 <= score <= 100:
    if score >= 90:
        print("отлично")
    elif score >= 75:
        print("хорошо")
    elif score >= 60:
        print("удовлетворительно")
    else:
        print("неудовлетворительно")
else:
    print("Балл вне диапазона 0-100")