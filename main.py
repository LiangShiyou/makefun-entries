line = 'Toast soft bun; smash 45g beef thin, salt, 90s/side; melt American cheese; add pickles, diced onion, ketchup, mustard; wrap 30s.'
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
print(line)
