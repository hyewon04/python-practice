# 5. 상품 가격을 기준으로 정렬하기

# 쇼핑몰 상품 목록을 가격이 높은 순서대로 정렬하세요.

# 요구 사항

# - sorted()와 lambda를 사용합니다.
# - price를 기준으로 내림차순 정렬합니다.
# - 원본 리스트는 변경하지 않습니다.

products = [
    {"name": "노트북", "price": 1500000},
    {"name": "마우스", "price": 30000},
    {"name": "키보드", "price": 120000},
    {"name": "모니터", "price": 350000}
]

result = sorted(products,
       key = lambda product:product["price"],
       reverse = True
)

for product in result:
    print(product["name"], product.get("price",0))