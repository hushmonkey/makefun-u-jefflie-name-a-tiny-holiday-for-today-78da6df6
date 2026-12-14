import os

TEXT = "Note-in-a-Book Day: slip one kind sentence into a book you return today, for whoever finds it next."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
