import os
print(os.getcwd())
print(os.path.exists("notes.txt"))

text = "Python"
print(text[0])
print(text[-1])
print(text[1:4])
print(text[::-1])

s = "  Hello, World  "
print(s.strip())
print(s.lower())
print(s.upper())
print(s.replace("l", "L"))
print(s.find("World"))
print(s.count("l"))
print("abc".startswith("a"))
print("abc".endswith("c"))
print("123".isdigit())

print("a,b,c".split(","))
print("-".join(["a", "b", "c"]))

price = 3.14159
print(f"{price:.2f}")

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Первая строка\n")
    file.write("Вторая строка\n")

with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Третья строка\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
print(content)

with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

