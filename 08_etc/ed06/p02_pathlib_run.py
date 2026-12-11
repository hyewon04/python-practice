# p02_pathlib_run.py
from pathlib import Path

file_path = Path("data") / "members.txt"

print(file_path.exists())