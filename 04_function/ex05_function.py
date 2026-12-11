# 5. 온라인 주문 처리 함수

# 온라인 쇼핑몰 주문 정보를 처리하는 create_order()함수를 작성하세요.
# 상품 명과 가격은 필수로 받고, 그 외 회원 배송 등의 추가 정보는 **kwargs로 받습니다.

def create_order(product, price, **kwargs):
    order = {
        'product':product,
        'price': price
    }

    for key,value in kwargs.items():
        order[key] = value

    return order

order = create_order(
    "노트북",
    1_200_000,
    user= "Kim",
    grade= "VIP",
    delivery= "서울"
)
    
print(order)