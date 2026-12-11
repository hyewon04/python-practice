# p09_readline_while_run.py
with open("member.txt", mode="r", encoding="utf-8")as file:
    while True:
        line = file.readline()

        if line == "":
            break

        # print(line,end="")
        print(line.strip())
