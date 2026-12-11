import random

# a이상 b이하의 임의의 정수(int)를 반환 합니다.
number = random.randint(1,10)

# 0.0이상 1.0미만의 임의의 실수(float)를 반환합니다.
num_float = random.random()

print(f'생성된 숫자:{number}')
print(f'numfloat: {num_float}')
