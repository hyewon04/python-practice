# 2. 쇼핑몰 회원 등급 별 할인 함수

# 쇼핑몰에서 회원 등급에 따라 서로 다른 할인율을 적용하는 클로저를 작성하세요.

# 요구 사항

# - create_discount(rate)함수를 작성합니다.
# - 내부 함수 discount(price)를 정의 합니다.
# - 외부 함수에서 전달 받은 할인율을 기억합니다.
# - 일반  회원은 0%, GOLD회원은 10%, VIP 회원은 20% 할인을 적용합니다.

def create_discount(rate):

    def discount(price):
        return price * (1-rate)
    
    return discount

normal = create_discount(0)
gold = create_discount(0.1)
vip = create_discount(0.2)

print(normal(100_000))
print(gold(100_000))
print(vip(100_000))