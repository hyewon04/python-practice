# p05_file_open_run.py

file = open("pcwk.txt","r", encoding="utf-8")

print("file:", file)
print(type(file))

file.close()