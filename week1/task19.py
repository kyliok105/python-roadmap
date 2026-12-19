words = input("Введите слова через пробел: ").split()
result = []

if words:
    for word in words:
        if word not in result:
            result.append(word)
    print(" ".join(result))
else:
    print("Поле пустое")