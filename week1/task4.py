summa = float(input("Введите сумму счета: "))
tips = float(input("Введите процент чаевых: "))

result = summa + summa/100*tips
print(round(result, 2))