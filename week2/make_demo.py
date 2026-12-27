import os

os.makedirs("demo_folder/sub", exist_ok=True)
os.makedirs("empty_folder", exist_ok=True)

files = {
    "report.txt": "a" * 100,
    "notes.txt": "hello",
    "photo.jpg": "x" * 2048,
    "Archive.zip": "z" * 500,
    "script.py": "print(1)",
    "data.TXT": "d" * 50,
}

for name, content in files.items():
    path = os.path.join("demo_folder", name)
    with open(path, "w", encoding="utf-8") as file:
        file.write(content)

with open(os.path.join("demo_folder", "sub", "inner.txt"), "w", encoding="utf-8") as file:
    file.write("inner")