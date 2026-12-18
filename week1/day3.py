count = 1
while count <= 5:
    print(count)
    count += 1

for i in range(5):
    print(i)

for i in range(1, 6):
    print(i)

for i in range(0, 10, 2):
    print(i)

for char in "Python":
    print(char)

for i in range(10):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)

total = 0
for i in range(1, 4):
    total += i
print(total)