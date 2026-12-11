# Comment : 주석은 프로그램 코드에 설명을 작성하기 위한 문장
# 1. 변수(Variable) : 프로그램에서 데이터를 저장하고 사용하기 위해 붙이는 이름 
import keyword

age = 21
height = 176.8
name = 'Python'
name01 = "Python"
message = '''hello
python
world
'''

user_name ="이상무"    # 문자 가능, 밑줄 가능, 숫자 가능
# 2name = "이상무2"    # 문법 오류: 변수 이름은 첫 글자 숫자 불가능
Name = 'james'
name = 'good'
# for = 'keyword'
# 이름 = '이상무'
# 나이 = 21
# my name = 'Python' # 공백 불가능
# my-name = 'Python' # 특수 문자 불가능
a,b,c = 1,2,3
x = y = z =100


print("="*50) # = 50번 출력, 문자열 연산가능
print("01_변수 선언")
print("="*50)
print(age)
print(height)
print('name=',name)
print("name01=", name01)
print('message=',message)
print('user_name=', user_name)
print('Name=',Name)
print('name=',name)
print('keyword:',keyword.kwlist)
# print(이름)
# print(나이)
print(a)
print(b)
print(c)
print(x,y,z)

# 2. 자료형 확인
print("="*50)
print("02_자료형 확인")
print("="*50)

name = "이상무"
age = 21
height = 178.5
student = True

print(type(name))
print(type(age))
print(type(height))
print(type(student))

x = 100
print(x, type(x))

x = "백"
print(x, type(x))

x = True
print(x, type(x))

# 3. 변수를 이용한 계산
print("="*50)
print("03_변수를 이용한 계산")
print("="*50)

price = 100000
quantity = 3
total_price = price * quantity

print('상품 가격:',price)
print('수량     :', quantity)
print('총 금액  :', total_price)

# 4. 변수의 값 변경하기
print("="*50)
print("04_변수의 값 변경하기")
print("="*50)

score = 80
print(score)
score = 90
print(score)

# 5. 값 교환
print("="*50)
print("05_값 교환")
print("="*50)

a = 10
b = 20
print(a,b)
a,b = b,a
print(a,b)