# p04_csv_writer.py

import csv

members = [
    ["member_id", "name", "age", "email"],
    ["user01", "이상무", "21", "jame@naver.com"],
    ["user02", "김철수", "20", "user02@naver.com"],
    ["user03", "이영희", "22", "user03@naver.com"],
]

with open("members_w.csv", "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(members)