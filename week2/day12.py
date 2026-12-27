import os

counts = {"b": 3, "a": 3, "c": 1}
pairs = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
print(pairs)
print(pairs[:2])

chars = [c if c.isdigit() else "_" for c in "a1b2"]
print("".join(chars))

os.listdir("folder")
path = os.path.join("folder", "a.txt")
os.path.isfile(path)
os.path.isdir("folder")
os.path.getsize(path)
os.path.splitext("data.TXT")
os.makedirs("a/b", exist_ok=True)

def main():
    name = input("Имя: ")
    if name == "":
        print("Ошибка")
        return
    print("Привет", name)

if __name__ == "__main__":
    main()