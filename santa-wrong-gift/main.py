line = "Ho ho, sorry: your wish list said 'quiet socks,' but the reindeer union read it as 'live octopus,' and I never argue with eight hooves."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
print(line)
