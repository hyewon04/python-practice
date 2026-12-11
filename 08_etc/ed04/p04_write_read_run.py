# p04_write_read_run.py

from pathlib import Path

# 1. 파일 경로 지정
file_path = Path("pcwk.txt")

# 2. 파일에 데이터 쓰기
with open(file_path,mode="w", encoding="utf-8") as file:
    file.write("안녕하세요.\n")
    file.write("오늘은 즐거운 목요일 입니다.\n")

print("파일 저장 완료!")

# 3. 파일에서 데이터 읽기
with open(file_path,"r", encoding="utf-8") as file:
    content = file.read()

print("파일 내용:")
print(content)