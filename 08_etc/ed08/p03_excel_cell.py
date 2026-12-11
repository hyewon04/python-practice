# p03_excel_cell.py
from openpyxl import load_workbook

wb = load_workbook("members.xlsx")
ws = wb["회원목록"]

# 특정 셀 읽기
print(ws['B2'].value) # 이상무

# 특정 셀 수정
ws['C2'] = 31

# 새로운 회원 추가
ws.append(["user04", "박민수", 27, "park@naver.com"])

wb.save("members.xlsx")
wb.close()