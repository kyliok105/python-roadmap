user = input("Введите текст: ")
counts = {}

for char in user:
    if char != " ":
        counts[char] = counts.get(char, 0) + 1

if counts:
    for char, count in counts.items():
        print(f"{char}: {count}")
else:
    print("Введите текст, содержащий не только пробелы")