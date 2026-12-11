# p10_file_open_t_run.py

file = open("new_pcwk.txt","rt", encoding="utf-8")

content = file.read()
print(content)
print(type(content))

file.close()