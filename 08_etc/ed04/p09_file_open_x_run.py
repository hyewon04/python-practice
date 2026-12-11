# p09_file_open_x_run.py

file = open("new_pcwk.txt","x", encoding="utf-8")

print(type(file))

file.write("새로운 내용을 추가합니다.\n")

file.close()