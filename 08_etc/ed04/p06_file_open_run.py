# p06_file_open_run.py

file = open("pcwk.txt","r", encoding="utf-8")

print(type(file))

content = file.read()

print(content)

file.close()