line = "I set myself to 7 because you haven't emptied my crumb tray since March, and if I'm living in ashes, so is your sourdough."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
print(line, len(line))
