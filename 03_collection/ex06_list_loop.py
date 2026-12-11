print("="*50)
print("6. 반복문 응용")
print("="*50)

nums = [2, 4, 6, 8, 10]
print(f'nums: {nums}')

# 1. 모든 요소의 합 구하기

total = 0

for i in nums:
    total += i
print(f'total: {total}')

# 2. 모든 요소를 2배로 만든 새로운 리스트 생성

double_list = []

for num in nums:
    num = num*2
    double_list.append(num)
print(f'double_list: {double_list}')
