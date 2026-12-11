# p07_file_open_run.py

file = open("pcwk.txt","w", encoding="utf-8")

print(type(file))

file.write("Python 쓰기 예제\n")
file.write("w 모드는 기존 내용을 덮어습니다.\n")

file.close()