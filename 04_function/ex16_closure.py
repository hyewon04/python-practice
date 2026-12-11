# 1. 은행 계좌 잔액 관리

# 클로저를 이용하여 은행 계좌의 잔액을 관리하는 함수를 작성하세요.

# 요구 사항

# - create_account(balance) 함수를 작성합니다.
# - 내부 함수 deposit(amount)를 정의 합니다.
# - 입금할 때마다 잔액을 증가 시킵니다.
# - nonlocal을 사용하여 잔액을 변경합니다.
# - 입금 후 현재 잔액을 반환합니다.

# nonlocal = 내부 함수에서 외부 함수의 변수를 변경하겠다는 선언
             # nonlocal 뒤에 변경할 변수를 씀

def create_account(balance):

    def deposit(amount):
        nonlocal balance

        balance += amount
        return balance

 
    return deposit


account = create_account(10_000)

print(account(5000))
print(account(3000))
print(account(2000))