# p07_csv_dic_reader.py

import csv

file_path = "members_dic.csv"

members = []

# csv 읽기
with open(file_path, "r", encoding="utf-8-sig", newline="")as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    print(f"fieldnames: {fieldnames}")

    for member in reader:
        print(member, type(member))
        if member["member_id"] == "hong":  # 홍의 나이 수정
            member["age"] = 26

        members.append(member)

# csv 다시 저장
with open(file_path, "w+", encoding="utf-8-sig", newline="")as file:
    writer = csv.DictWriter(file, fieldnames)

    writer.writeheader()
    writer.writerows(members)

print("수정 완료")