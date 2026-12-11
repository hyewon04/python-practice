# p13_iterdir.py

from pathlib import Path

directory = Path("./")

for path in sorted(directory.iterdir()):
    if path.is_file():
        print(path.name)

    elif path.is_dir():
        print(path.name+"/")