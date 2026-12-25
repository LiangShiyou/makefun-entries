line = "I didn't ring at six because your snooze finger has hit me 400 times and I finally filed for emotional damages."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
print(line)
