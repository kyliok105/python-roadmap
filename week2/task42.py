from storage import load_data, save_data
from utils import read_float

def add_expense(expenses, category, amount):
    category = category.strip().lower()
    if category == "":
        raise ValueError("категория не может быть пустой")
    elif amount <= 0:
        raise ValueError("сумма должна быть больше нуля")
    else:
        expenses.append({"category": category, "amount": amount})

def grand_total(expenses):
    total = 0.0
    for expense in expenses:
        total += expense["amount"]
    return total

def totals_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals

result = load_data("expenses.json")
if type(result) is not list:
    result = []
while True:
    a = input("1. Добавить расход\n2. Итоги по категориям\n3. Общая сумма\n0. Выйти\n")
    if a == "1":
        category = input("Категория: ")
        amount = read_float("Сумма: ")
        try:
            add_expense(result, category, amount)
        except ValueError as error:
            print(f"Ошибка: {error}")
        else:
            save_data(result, "expenses.json")
            print("Расход добавлен")
    elif a == "2":
        totals_category = totals_by_category(result)
        if totals_category:
            for category, total in totals_category.items():
                print(f"{category}: {round(total, 2)}")
        else:
            print("Расходов нет")
    elif a == "3":
        print(f"Всего: {round(grand_total(result), 2)}")
    elif a == "0":
        print("До свидания!")
        break
    else:
        print("Команда неизвестна")