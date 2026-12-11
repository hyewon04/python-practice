# p11_for_run.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    for line in file:
        print(line.strip())