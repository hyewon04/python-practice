# p12_mkdir.py

from pathlib import Path

directory = Path("data/backup/b_20261106")

directory.mkdir(
    parents=True,
    exist_ok=True
)

print("디렉터리 생성 완료")