import os

LINE = "At 3 a.m. you whisper 'just a little cheese,' then eat it straight from the bag in my light like a raccoon with a mortgage—and somehow I'm the one who has to keep the light on for it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
