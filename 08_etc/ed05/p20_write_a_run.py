# p20_write_a_run.py

# 첫 번째 파일 저장
with open("log.txt", mode="w", encoding="utf-8") as file:
    file.write("첫 번째 데이터\n")

# 파일에 내용 추가
with open("log.txt", mode="a", encoding="utf-8") as file:
    file.write("두 번째 데이터\n")
    file.write("매우 즐거운 금요일 입니다.\n")

# 파일 읽기
with open("log.txt", mode="r", encoding="utf-8") as file:
    print(file.read())
