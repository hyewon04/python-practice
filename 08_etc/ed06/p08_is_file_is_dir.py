# p08_is_file_is_dir.py

from pathlib import Path

file_path = Path("./data")

if file_path.is_file():
    print("파일입니다.")

elif file_path.is_dir():
    print("디렉터리입니다..")
else:
    print("파일 또는 디렉터리가 존재하지 않습니다.")