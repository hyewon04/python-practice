# p15_write_run.py
with open("hello.txt", mode="w", encoding="utf-8") as file:
    file.write("안녕하세요.\n")
    file.write("파일 쓰기 예제입니다.\n")

print("파일 저장 완료")