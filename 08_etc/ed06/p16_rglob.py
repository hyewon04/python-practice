# p16_rglob.py

from pathlib import Path

directory = Path("./")

for path in directory.rglob("*.py"):
    if path.is_file():
        print(f"파일명: {path.name}" )
        print(f"경로: {path.resolve()}" )
        print(f"경로: {path.stat().st_size:,} bytes")
        print("-"*50)