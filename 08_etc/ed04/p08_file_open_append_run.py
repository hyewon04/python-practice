# p08_file_open_append_run.py

file = open("pcwk.txt","a", encoding="utf-8")

print(type(file))

file.write("새로운 내용을 추가합니다.\n")

file.close()