import os

# v1 draft dying-phone line.
LINE = "I'm at 3%, and if you open one more app, my final notification will be, \"Have you tried turning your life around?\""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
