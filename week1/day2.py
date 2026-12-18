print(5 > 3)
print(5 == 5)
print(5 != 3)
print(5 <=4 )

temperature = 25

if temperature > 30:
    print("Жарко")
elif temperature > 15:
    print("Тепло")
else:
    print("Прохладно")

age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("Проходите")

if not has_ticket:
    print("Купите билет")
