# p19_write_w_run.py

# 첫 번째 파일 저장
with open("sample2.txt", mode="w", encoding="utf-8") as file:
    file.write("첫 번째 데이터\n")

# 두 번째 파일 저장
with open("sample2.txt", mode="w", encoding="utf-8") as file:
    file.write("두 번째 데이터\n")

# 파일 읽기
with open("sample2.txt", mode="r", encoding="utf-8") as file:
    print(file.read())
