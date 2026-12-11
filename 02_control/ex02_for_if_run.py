# for+if 응용 예
print("="*50)
print("1~30에서 3의 배수의 합계를 출력하세요")
print("="*50)

# total = 0
# numbers = ""

# for i in range(1,31):
#     if i % 3 == 0:
#         total += (i)
#         numbers += str(i) + " "

# print(f'3의 배수: {numbers}')
# print(f'합계: {total}')

total = 0

for i in range(1,31):
    if i % 3 == 0:
        print(i, end= " ")
        total += (i)
        
print(f'\n합계: {total}')