# p15_rglob.py

from pathlib import Path

directory = Path("./")

for path in directory.rglob("*.txt"):
    print(path.name)