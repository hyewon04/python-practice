# p08_readline_run.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    line1 = file.readline()
    line2 = file.readline()

print("첫 번째 회원:", line1, end="")
print("두 번째 회원:", line2, end="")