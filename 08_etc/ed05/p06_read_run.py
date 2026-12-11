# p06_read_run.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    content = file.read(4)

print(content)
print("자료형:", type(content))