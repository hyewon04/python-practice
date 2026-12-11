# p22_mode_x_run.py
try:
    with open("new_file.txt", "x", encoding="utf-8") as file:
        file.write("새로운 파일 생성\n")

    print("파일 생성 완료!")

except FileExistsError:
    print("이미 존재하는 파일입니다.")