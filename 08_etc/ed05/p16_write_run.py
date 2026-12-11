# p16_write_run.py
with open("hello.txt", mode="w", encoding="utf-8") as file:
    count = file.write("Python")
    count_han = file.write("파이썬")

print("기록한 문자 수:", count)
print("기록한 문자 수(한글):", count_han)
