import os

JOKE = "My Wi-Fi password is 'incorrect' \u2014 so every time I mistype it, the router helpfully agrees with me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE + "\n")
