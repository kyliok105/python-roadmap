def factorial(n):
    if n >= 0:
        result = 1
        for i in range(1, n+1):
            result *= i
        return result

def digit_sum(n):
    if n < 1:
        return None
    else:
        result = 0
        while n > 0:
            result += n % 10
            n //=10
        return result

def fibonacci(n):
    if n < 1:
        return None
    else:
        result = []
        a = 1
        b = 1
        for i in range(n):
            result.append(a)
            a, b = b, a + b
        return result

print(factorial(5))
print(factorial(1))
print(factorial(0))
print(factorial(10))
print(factorial(-4))
print(digit_sum(1234))
print(digit_sum(5))
print(digit_sum(100))
print(digit_sum(9999))
print(digit_sum(0))
print(digit_sum(-12))
print(fibonacci(1))
print(fibonacci(2))
print(fibonacci(5))
print(fibonacci(10))
print(fibonacci(0))
