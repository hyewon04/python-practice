# p17_write_run.py
with open("hello.txt", mode="w", encoding="utf-8") as file:
    count = file.write(str(88))
