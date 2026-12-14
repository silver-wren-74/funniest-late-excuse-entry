import os

TEXT = "Sorry I'm late: Hart's parrot copied my 6:47 alarm, and she charged me three crackers to stop it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
