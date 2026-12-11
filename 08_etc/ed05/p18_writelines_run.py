# p18_writelines_run.py
members =[
    "hong, 홍길동, hong@naver.com\n",
    "kim, 김철수, kim@naver.com\n",  
    "lee, 이영희, lee@naver.com\n"
]

with open("members.txt","w",encoding="utf-8") as file:
    file.writelines(members)

print("회원 목록 저장 완료")