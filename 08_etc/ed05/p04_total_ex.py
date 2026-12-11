# p04_total_ex.py
from pathlib import Path

# 회원 데이터 파일
file_path = Path("member.txt")

# 1. 회원 정보 저장
with open(file_path, mode="w", encoding="utf-8") as file:
    file.write("hong, 홍길동, hong@naver.com\n")
    file.write("kim, 김철수, kim@naver.com\n")
    file.write("lee, 이영희, lee@naver.com\n")

print("회원 정보 저장 완료")

# 2. 회원 정보 읽기
with open(file_path, mode="r", encoding="utf-8") as file:
    content=file.read()

print("\n [회원 목록]")
print(content)

# 3. 파일 상태: 파일 존재 여부, 크기
print("파일 존재 여부:",file_path.exists())
print("파일 크기:", file_path.stat().st_size,"bytes")