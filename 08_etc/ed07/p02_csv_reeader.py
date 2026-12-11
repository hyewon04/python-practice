# p02_csv_reeader.py

import csv

with open("members.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("컬럼:", header)

    for row in reader:
        # print(row,type(row))
        print (row)