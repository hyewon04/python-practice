# p06_path_prop_run.py

from pathlib import Path

file_path = Path("./data/members.txt")

print("전체 경로:",file_path)
print("파일 이름:",file_path.name)
print("파일 확장자:",file_path.suffix)
print("파일 이름:",file_path.stem)
print("상위 디렉터리:",file_path.parent)
print("경로 구성 요소:",file_path.parts)

print(file_path.exists())