import os

# A dying phone's revenge: it refuses to go alone.
LINE = "You ignored me at 20%, 10%, and 5% — so at 3%, I'm not dying alone: I'm taking your unsaved game with me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
