# p10_readlines_run.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    lines = file.readlines()

print(lines)
print(type(lines))
print("전체 회원 수:", len(lines))

print("첫 번째 회원", lines[0].strip())
print("마지막 회원", lines[-1].strip())