print("="*50)
print("1. 학생 정보 조회하기")
print("="*50)

student = {
    "name": "Kim",
    "age": 25,
    "score": 90
}

print(f'이름:{student.get("name")}')
print(f'나이:{student.get("age")}')
print(f'점수:{student.get("score")}')

print("="*50)
print("2. 회원 정보 추가 및 수정하기")
print("="*50)

user = {
    "user_id": "kim",
    "name": "Kim",
    "grade": "NORMAL"
}

# 새로운 데이터 추가
user['email'] = "jame@naver.com"
# 수정
user['grade'] = "VIP"

print(user)