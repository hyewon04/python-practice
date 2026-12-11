# p12_for_run_enumerate.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    for no, line in enumerate(file,start=1):
        print(f"{no}.{line.strip()}")