# p01_csv_reader.py

import csv

with open("members.csv",mode="r", encoding="utf-8")as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)