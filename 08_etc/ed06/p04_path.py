# p04_path.py

from pathlib import Path

base_dir = Path("./")
# ./ = 현재 디렉터리
# C:\AI_CAMP_20260921\01_PYTHON\WORKSPACE\08_etc\ed06\data\members.txt
file_path = base_dir/"data"/"members.txt"


print(file_path)            # 상대 경로
print(file_path.resolve())  # 절대 경로