# p03_csv_reeader.py

import csv

with open("members.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)

    reader = csv.reader(file)
    next(reader)

    for row in reader:
        member_id, name, age, email = row
        print(f"아이디: {member_id}")
        print(f"이름: {name}")
        print(f"나이: {age}")
        print(f"이메일: {email}")
        print("-"*30)