print("="*50)
print("3. 단어 출력 횟수 계산하기")
print("="*50)

words = [
    "Python","Java","Oracle",
    "Python","Oracle","FastAPI"
]

word_count ={}

# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1

# print(word_count)

for word in words:
    word_count[word] = word_count.get(word,0) +1

print(word_count)