def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

def is_leap_year(year):
    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
        return True
    else:
        return False

def is_prime(n):
    if n < 2:
        return False
    else:
        for i in range(2, n - 1):
            if n % i == 0:
                return False
    return True

print(is_even(4))
print(is_even(7))
print(is_even(0))
print(is_even(-3))
print(is_leap_year(2024))
print(is_leap_year(1900))
print(is_leap_year(2000))
print(is_leap_year(2026))
print(is_prime(2))
print(is_prime(7))
print(is_prime(9))
print(is_prime(1))
print(is_prime(0))
print(is_prime(-5))
print(is_prime(97))
print(is_prime(100))