# p02_excel_read.py
from openpyxl import load_workbook

wb=load_workbook("members.xlsx")

ws=wb["회원목록"]

for row in ws.iter_rows(values_only=True):
    print(row)

wb.close()