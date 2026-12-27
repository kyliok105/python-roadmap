from task48 import is_prime, digit_sum, char_counts, to_int

print(is_prime(2), is_prime(3), is_prime(97), "| ожидается True True True")
print(is_prime(9), is_prime(100), is_prime(1), is_prime(0), is_prime(-5), "| ожидается False False False False False")
print(digit_sum(1234), digit_sum(5), digit_sum(100), digit_sum(9999), "| ожидается 10 5 1 36")
print(digit_sum(0), digit_sum(-12), "| ожидается None None")
print(char_counts("banana"), "| ожидается {'b': 1, 'a': 3, 'n': 2}")
print(char_counts("a b a"), "| ожидается {'a': 2, 'b': 1}")
print(char_counts("Aa"), "| ожидается {'A': 1, 'a': 1}")
print(char_counts(""), char_counts("   "), "| ожидается {} {}")
print(to_int("42"), to_int(" 7 "), to_int("-8"), "| ожидается 42 7 -8")
print(to_int("abc"), to_int("3.5"), to_int(""), "| ожидается None None None")