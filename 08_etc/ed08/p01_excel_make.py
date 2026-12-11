# p01_excel_make.py
from openpyxl import Workbook

# Excel 워크북 생성
wb = Workbook()

# 워크시트 선택
ws = wb.active
ws.title = "회원목록" # 시트 이름 설정

members = [
    ["member_id", "name", "age", "email"],
    ["user01", "이상무", 21, "jame@naver.com"],
    ["user02", "김철수", 20, "user02@naver.com"],
    ["user03", "이영희", 22, "user03@naver.com"],
]

# 데이터 입력
for member in members:
    ws.append(member)

# Excel 파일 저장
wb.save("members.xlsx")

print("Excel 파일 생성 완료!")

