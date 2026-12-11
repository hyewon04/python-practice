# 2. 조건 함수를 이용한 데이터 필터링

# 조건을 검사하는 함수를 전달하여 필요한 데이터만 선택해 보겠습니다.

numbers = [10, 25, 30, 55, 60, 75, 80]

# is_evem(): 짝수이면 True 그렇지 않으면 False
def is_even(number):
    return number % 2 == 0

# is_over_50(): 50이상 이면 True 그렇지 않으면 False Return
def is_over_50(number):
    return number >= 50

print(list(filter(is_even,numbers)))
print(list(filter(is_over_50,numbers)))