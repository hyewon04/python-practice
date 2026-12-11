# p23_path_write_test_run.py
from pathlib import Path

file_path = Path("hello.txt")

count = file_path.write_text(
    "안녕하세요.\nPython파일 쓰기 예제입니다.",
    encoding="utf-8"
)

print("기록한 문자 수:", count)
print("파일 존재:",file_path.exists())