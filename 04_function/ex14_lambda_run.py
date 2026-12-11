# 4. 우수 회원 데이터 추출하기

# 쇼핑몰 회원들의 구매 금액이 리스트에 저장되어 있습니다. 구매 금액이 50만 원 이상인 회원만 추출하세요.

# 요구 사항

# - filter()와 lambda를 사용합니다.
# - 구매 금액이 500,000원 이상인 회원을 선택합니다.
# - 결과를 리스트로 반환합니다.

members = [
    {"name": "Kim", "price": 800000},
    {"name": "Lee", "price": 300000},
    {"name": "Park", "price": 1200000},
    {"name": "Choi", "price": 450000},
    {"name": "Jung", "price": 650000}
]

result = list(filter(lambda member: member["price"] >= 500000, members))

for member in result:  #list를 dict로 바꾸는 법
    print(member)