print("="*50)
print("8. 최대값/최소값 문제")
print("="*50)

scores = [88, 95, 70, 100, 67, 82]

# 1. 최고 점수 출력
# max = scores[0]

# for score in scores:
#     if max < score:
#         max = score
# print(f'최고 점수: {max}')

print(f'최고 점수: {max(scores)}')

# 2. 최저 점수 출력
# min = scores[0]

# for score in scores:
#     if min > score:
#         min = score
# print(f'최고 점수: {min}')

print(f'최저 점수: {min(scores)}')

# 3. 평균 구하기
# total = 0

# for score in scores:
#     total += score

# avg = total / len(scores)
# print(f'평균: {avg:.2f}')

average = sum(scores) / len(scores)
print(f'평균: {average:.2f}')



