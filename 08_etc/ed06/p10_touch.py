# p10_touch.py

from pathlib import Path

file_path = Path("sample2.txt")
try:
    file_path.touch(mode=0o766,exist_ok=False)

    print("파일 생성 여부:",file_path.exists())

except FileExistsError:
    print("이미 존재하는 파일입니다.")