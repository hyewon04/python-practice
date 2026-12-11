# p07_exists.py

from pathlib import Path

file_path = Path("./data/members.txt")

if file_path.exists():
    print("파일이 존재 합니다.")
else:
    print("파일이 존재하지 않습니다.")