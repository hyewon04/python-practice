# p11_mkdir.py

from pathlib import Path

directory = Path("data2")

directory.mkdir(exist_ok=True)

print("디렉터리 생성 완료")