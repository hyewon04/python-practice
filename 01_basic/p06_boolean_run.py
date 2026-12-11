print("="*50)
print("01_논리형")
print("="*50)

is_student = True
is_login = False

print(f'is_student: {is_student}')
print(f'is_login: {is_login}')

# Python에서 논리형의 자료형은 bool입니다.
is_student = True
print(f'is_student: {is_student},type:{type(is_student)}')

print("="*50)
print("02_비교 연산의 결과는 bool")
print("="*50)

age = 25

print(age == 25)
print(age > 20)
print(age < 20)

print("="*50)
print("03_문자열 비교 연산의 결과는 bool")
print("="*50)

language = "Python"

print(language == "Python")
print(language == "Java")

result = language == "Python"

print(f'result:{result}, type:{type(result)}')

print("="*50)
print("04_논리 연산")
print("="*50)

# and
age = 25
has_license = True

print(age >= 20 and has_license)

# or
is_admin = False
is_manager = True

print(is_admin or is_manager)

# not
is_login = True

print(is_login)
print(not is_login)

print("="*50)
print("05_bool과 조건문")
print("="*50)

is_login = False

if is_login:
    print('로그인 상태입니다.')

print('프로그램 수행 종료!')

print("="*50)
print("06_bool() 함수)")
print("="*50)

print(bool(1))  # True
print(bool(0))  # False

print(bool("python"))  # True
print(bool(""))        # False

# print(bool(False)) # 임시 주석
print(bool(0))
print(bool(0.0))
print(bool(None))
print(bool(""))