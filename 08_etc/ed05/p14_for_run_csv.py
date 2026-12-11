# p14_for_run_csv.py
from pathlib import Path

file_path = Path("member.txt")

try:
    with open("member.txt", mode="r", encoding="utf-8")as file:
        for line in file:
            member_id, name, email = line.strip().split(",")

            print(f"아이디: {member_id}")
            print(f"이름: {name}")
            print(f"이메일: {email}")
            print("-"*50)

except FileNotFoundError:
    print("파일이 존재하지 않습니다.")
except PermissionError:
    print("파일이 접근 권한이 없습니다.")
except UnicodeDecodeError:
    print("파일 인코딩을 확인하세요.")
except OSError:
    print("파일 처리 오류")