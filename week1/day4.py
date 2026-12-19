numbers = [10, 20, 30]
print(numbers[0])
print(numbers[-1])
print(len(numbers))

numbers.append(40)
numbers.remove(20)
last = numbers.pop()
print(30 in numbers)

items = [1, 2, 3, 4, 5]
print(items[1:4])
print(items[:2])
print(items[2:])

for item in items:
    print(item)

for i, item in enumerate(items):
    print(i, item)

items.sort()
sorted_items = sorted(items)

parts = input("Числа через пробел: ").split()

user = {"name": "Анна", "age": 25}
print(user["name"])
user["city"] = "Харьков"
print(user.get("phone"))
print(user.get("phone", "-"))
del user["age"]
print("name" in user)

for key, value in user.items():
    print(key, value)

counts = {}
for char in "hello":
    counts[char] = counts.get(char, 0) + 1
print(counts)

a = [1, 2, 3]
b = a
b.append(4)
print(a)
c = a.copy()

