import os

# v3: "since March" dates the postponed update, sharpening the gag.
LINE = "I'm at 3%: open one more app and my final words will be that software update you've postponed since March."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
