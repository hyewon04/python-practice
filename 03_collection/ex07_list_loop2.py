print("="*50)
print("7. 리스트 응용")
print("="*50)

nums = [1, 2, 3, 4, 5, 6, 7, 8]
print(f'원본: {nums}')

# 1. 홀수만 추출
# for i in nums:
#     if i % 2 == 1:
#         print(i,end=" ")

# 리스트 컴프리헨션
odds = [i for i in nums if i % 2 !=0]
print(odds)


# 2. 각 요소의 제곱값 리스트 생성

# for i in nums:
#     square_list.append(i**2)
# print(f'square_list: {square_list}')

# 리스트 컴프리헨션
square_list = [i**2 for i in nums]
print(square_list)