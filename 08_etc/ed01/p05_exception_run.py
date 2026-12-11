# p05_exception_run.py

try:
    number = int(input("숫자를 입력하세요:"))
    result = 10/number
    print("result:", result)

except ValueError as e:
    print("예외 클래스:", type(e).__name__) # type(e) = <class'ValueError'>
    print("예외 메세지:", e)
    print("숫자만 입력해야 합니다.")

print("프로그램 종료!")