# p13_for_run_csv.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    for line in file:
        member_id, name, email = line.strip().split(",")

        print(f"아이디: {member_id}")
        print(f"이름: {name}")
        print(f"이메일: {email}")
        print("-"*50)