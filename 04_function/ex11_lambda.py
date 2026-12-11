# 문제 1. 회원 등급별 할인 금액 계산

# 쇼핑몰에서 상품 가격과 할인율을 전달받아 최종금액을 계산하는 lambda함수를 작성하세요

# 요구사항

# - lambda를 사용하여 discount 함수를 작성합니다.
# - 상품 가격과 할인율을 매개 변수로 받습니다.
# - 최종 결제 금액을 반환합니다.

discount=lambda price, rate: price * (1-rate)

print(discount(100000,0.1))
print(discount(200000,0.2))