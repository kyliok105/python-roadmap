def squares(n):
    if n < 1:
        return []
    else:
        return [n * n for n in range(1, n+1)]

def evens(numbers):
    return [number for number in numbers if number % 2 == 0]

def lengths(words):
    return {w: len(w) for w in words}

def long_words(text, min_len):
    return [w.strip(".,!?") for w in text.split() if len(w.strip(".,!?")) >= min_len]

print(squares(5))
print(squares(1))
print(squares(0))
print(squares(-3))
print(evens([1, 2, 3, 4, 6]))
print(evens([1, 3]))
print(evens([]))
print(evens([-2, 0, 5]))
print(lengths(["кот", "лошадь"]))
print(lengths(["a", "a"]))
print(lengths([]))
print(long_words("Я учу Python. Это интересно!", 4))
print(long_words("Я учу Python. Это интересно!", 3))
print(long_words("Привет, мир!", 4))
print(long_words("Привет, мир!", 10))