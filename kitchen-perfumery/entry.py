line = "Santal-inspired 100g concentrate: top: cardamom 6g, violet leaf accord 4g, pink pepper 2g. Heart: iris butter accord 10g, ambrette seed 8g, papyrus accord 6g. Base: sandalwood oil 28g, cedarwood 14g, leather accord 8g, amber accord 14g. Dilute 18g concentrate in 82g perfumer's alcohol (18%). Mix base, heart, top; rest 48h, add alcohol, macerate 4 weeks dark, shake weekly, chill-filter. Patch test inner elbow 24h; avoid broken skin, eyes, pregnancy; flammable, keep from children."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(line)
print(line)
