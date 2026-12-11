# 2. 함수 반환 값을 두 배로 만들기

# 함수의 반환 값이 숫자일 때 그 값을 두 배로 만들어 반환하는  double_result 데코레이터를 작성하세요.

# 요구 사항:

# - 원래 함수의 매개변수를 그대로 전달합니다.
# - *args, **kwargs를 사용합니다.
# - 원래 함수의 반환 값에 2를 곱합니다.

def double_result(func):

    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        return result *2
    
    return wrapper

@double_result
def add(a,b):
    return a + b
    
print(add(10, 20))
print(add(5, 15))