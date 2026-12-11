# p24_path_path_write_test_run.py
from pathlib import Path

file_path = Path("hello.txt")

with file_path.open(mode="a",encoding="utf-8") as file:
    file.write("\n새로운 내용을 추가합니다.")