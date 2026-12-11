# 2. 조건 함수를 이용한 데이터 필터링

# 조건을 검사하는 함수를 전달하여 필요한 데이터만 선택해 보겠습니다.

numbers = [10, 25, 30, 55, 60, 75, 80]

# is_evem(): 짝수이면 True 그렇지 않으면 False
def is_even(number):
    """
    짝수 판별 함수

     Args:
        number (int) 숫자 입력

    Return:
        짝수이면 True 그렇지 않으면 False
    """
    return number % 2 == 0

# is_over_50(): 50이상 이면 True 그렇지 않으면 False Return
def is_over_50(number):
    """
        50이상 판별 함수

        Args:
            number (int) 숫자 입력

        Return:
            50이상이면 True 그렇지 않으면 False
    """
    return number >= 50

def filter_data(numbers,condition):
    result = []
    # 반복문
    # 함수호출(numbers) == True -> result에 추가

    for number in numbers:
        if condition(number) == True: # True 생략가능
            result.append(number)
    
    return result

print(filter_data(numbers, is_even))
print(filter_data(numbers, is_over_50))