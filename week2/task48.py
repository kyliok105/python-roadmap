def is_prime(n):
    if n <= 1:
        return False
    else:
        for i in range(2, n):
            if n % i == 0:
                return False
            else:
                continue
        return True

def digit_sum(n):
    if n < 1:
        return None
    else:
        result = 0
        while True:
            result += n % 10
            n //= 10
            if n < 1:
                break
    return result

def char_counts(text):
    counts = {}
    for char in text:
        if char != " ":
            counts[char] = counts.get(char, 0) + 1
    return counts

def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None