# p05_csv_reade_bom.py

from pathlib import Path

file_path = Path("members_w.csv")

with file_path.open("rb") as file:
    bom = file.read(3)

print("BOM:", bom)
print("HEX:", bom.hex(" ").upper())