import random

print("="*50)
print("숫자 맞히기 게임")
print("="*50)


answer = random.randint(1,10)  # 첫자리 끝자리 둘다 포함(1~10까지)
# print(f'answer:{answer}')

while True:
    number = int(input("1~10 숫자를 입력하세요: "))
    if number < answer:
        print("더 큰 숫자입니다.")
    elif number > answer:
        print("더 작은 숫자입니다.")
    else:
        print("정답입니다.")
        break