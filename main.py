line = "Meet Ctrl-Z: Santa's backup reindeer, summoned only when Dasher deletes Christmas and everyone pretends it was planned."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
print(line)
