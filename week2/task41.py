def total_price(prices, discount_percent):
    total = 0
    for i in range(len(prices)):
        total += prices[i]
    if total > 1000:
        total = total - total * discount_percent / 100
    return total

def count_cheap(prices, limit):
    count = 0
    for price in prices:
        if price < limit:
            count += 1
    return count

def cheapest_three(prices):
    sorted_prices = prices.copy()
    sorted_prices.sort()
    return sorted_prices[:3]


prices = [400, 150, 900, 50, 700]

print("Сумма со скидкой 10%:", total_price(prices, 10))
print("Дешевле 500:", count_cheap(prices, 500))
print("Три самых дешёвых:", cheapest_three(prices))
print("Первый товар в списке:", prices[0])