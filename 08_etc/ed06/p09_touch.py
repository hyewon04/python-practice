# p09_touch.py

from pathlib import Path

file_path = Path("sample.txt")

file_path.touch()

print("파일 생성 여부:",file_path.exists())