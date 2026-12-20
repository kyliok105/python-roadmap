from time import process_time_ns


def greet(name):
    return f"Привет, {name}!"

message = greet("Анна")
print(message)

def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

x = add_print(2, 3)
y = add_return(2, 3)
print(y * 10)

def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(2, 10))
print(power(exponent=3, base=2))

def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 9])

def f():
    secret = 42
    return secret

f()
print(secret)

def area(width, height):
    """Возвращает площадь прямоугольника."""
    return width * height

def is_even(n):
    return n % 2 == 0

def count_even(numbers):
    count = 0
    for n in numbers:
        if is_even(n):
            count += 1
    return count

