# p10_file_open_t_run.py

file = open("image.jpeg","rb")

content = file.read()

print(content)
print(type(content))

file.close()