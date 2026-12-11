# for+if 응용 예
print("="*50)
print("문자열에서 모음 찾기")
print("="*50)

# word = "Python Programing"

# for ch in word:
#     if ch in "aeiouAEIOU":
#         print(ch)


# 소문자로 바꿔서 계산
word = "Python Programing"

for ch in word:
    if ch.lower() in "aeiou":
        print(ch)