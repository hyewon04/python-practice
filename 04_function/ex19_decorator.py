# 1. 함수 실행 전 후 로그 출력

# 함수가 실행되기 전에는 “함수 실행 시작”, 실행된 후에는 “함수 실행 종료” 를 출력하는  execution_log 데코레이터를 작성하세요.

# 요구 사항:

# - execution_log(func)함수를 정의합니다.
# - 내부 함수 wrapper()를 작성합니다.
# - @execution_log를 사용하여 hello() 함수에 적용합니다.

def execution_log(func):

    def wrapper():
        print("함수 실행 시작")
    
        func()
            
        print("함수 실행 종료")
        
    return wrapper


@execution_log
def hello():
    print("Hello Python")

@execution_log
def goodbye():
    print("Goodbye Python")

    
hello()
print("-"*50)
goodbye()