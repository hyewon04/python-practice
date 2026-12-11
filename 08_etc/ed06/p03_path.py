# p03_path.py
from pathlib import Path

# 상대 경로
path1 = Path("data/member.txt")
# data 폴더 안에 member.txt

# 절대 경로
path2 = Path(
    r"C:\AI_CAMP_20260921\01_PYTHON\WORKSPACE\08_etc\ed06\data\members.txt"
)
# 파일 우클릭 copy path

print(path1,type(path1))
print(path2,type(path2))