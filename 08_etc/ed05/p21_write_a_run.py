# p21_write_a_run.py 

# 회원 정보 추가
member_id = input("회원 아이디:")
name = input("회원 이름:")
email = input("회원 이메일:")

with open("members3.csv","a",encoding="utf-8") as file:
    file.write(f"{member_id},{name},{email}\n")

print("회원 정보가 추가 되었습니다.")