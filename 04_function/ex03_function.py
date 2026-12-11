# 상품 할인 가격 계산

# 상품 가격과 할인율을 전달 받아 최종 가격을 계산하는 
# calculate_price()함수를 작성하세요.
# 최종가격 = 가격 * (1 - 할인율)

def calculate_price(price,rate= 0.1):
    final_price = price *( 1 - rate)
    discount = price - final_price
    return  final_price, discount

final_price, discount = calculate_price(100_000,0.2)

print("할인 금액:", discount)
print("최종 가격:", final_price)

