# p14_glob.py

from pathlib import Path

directory = Path("./")

for path in directory.glob("*.txt"):
    print(path.name)