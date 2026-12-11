print("="*50)
print("1부터 100까지 짝수 합계 구하기")
print("="*50)


i = 1
total = 0

while i <= 100:
    if i % 2 ==0:
        total += i
    i += 1

print(f'합계: {total}')