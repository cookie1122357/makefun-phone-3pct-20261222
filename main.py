import os

# v2: first-person phone, last-words twist on the postponed update.
LINE = "I'm at 3%: open one more app and my last words will be a software update you keep postponing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
