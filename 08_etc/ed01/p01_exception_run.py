# p01_exception_run.py

try:
    number = int(input("숫자를 입력하세요:"))
    print(number)
except ValueError:
    print("숫자만 입력해야 합니다.")