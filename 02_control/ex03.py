# 조건문 응용 문제
# 문제 . BMI 판정하기

height = None
weight = None
bmi = None

height = float(input("키(cm): "))
weight = float(input("몸무게(kg): "))

# cm -> m 변환
height = height / 100

# BMI 계산식
bmi = weight / height**2
print(f'BMI: {bmi:.2f}')

# 판단
if bmi < 18.5:
    print("판정: 저체중")
elif bmi < 23:
    print("판정: 정상")
elif bmi < 25:
    print("판정: 과체중")
else:
    print("판정: 비만")

