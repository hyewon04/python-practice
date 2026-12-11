# p07_read_run.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    print("첫 번째:",file.read(4))
    print("두 번째:",file.read(1))
    print("세 번째:",file.read(3))
