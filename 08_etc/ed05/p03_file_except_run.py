# p03_file_except_run.py

try:
    with open("member.txt",mode = "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

except FileNotFoundError as e:
    print("파일이 존재하지 않습니다.")
except PermissionError:
    print("파일이 접근 권한이 없습니다.")
except LookupError:
    print("파일 인코딩을 확인하세요.")

print("프로그램 종료")