# p06_csv_dic_writer.py

import csv

members = [
    {
        "member_id": "hong",
        "name": "홍길동",
        "age": 25,
        "email": "hong@example.com"
    },
    {
        "member_id": "kim",
        "name": "김철수",
        "age": 30,
        "email": "kim@example.com"
    }
]

filenames = ["member_id","name","age","email"]

with open("members_dic.csv", "w", encoding="utf-8-sig",newline="")as file:
    writer = csv.DictWriter(file,fieldnames=filenames)

    writer.writeheader()
    writer.writerows(members)