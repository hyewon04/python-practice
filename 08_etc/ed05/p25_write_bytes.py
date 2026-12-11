# p25_write_bytes.py
from pathlib import Path

data = b"Python Binary Data"

file_path = Path("sample.bin")

count = file_path.write_bytes(data)
print("기록한 바이트 수:", count)