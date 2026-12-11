# 3.  함수 실행 시간 측정하기

# 함수의 실행 시간을 측정하여 출력하여 time데코레이터를 작성하세요.

# 요구 사항

# - time.perf_counter()를 사용합니다.
# - 실행 시작 시간과 종료 시간의 차이를 계산합니다.
# - 실행 시작을 소수점 넷째 자리까지 출력합니다.
# - 원래 함수의 반환 값을 유지합니다.

import time


def timer(func):

    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            result = func(*args, **kwargs)  
        finally:
            end = time.perf_counter()  
            print(f"실행 시간: {end - start:.5f}초")

        return result
        
    return wrapper

@timer
def calculate():
    total = 0
    
    for i in range(1,1000001):
        total += i
        
    return total

print("결과:", calculate())