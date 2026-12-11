# p01_file_close_run.py

file = open("sample.txt", "w", encoding="utf-8")

file.write("파일 닫기 테스트")
print("닫기 전:", file.closed) # False : 파일이 열려있음

file.close()
file.write("파일 닫기 테스트")
print("닫기 후:", file.closed) # True : 파일이 닫혀있음