# 3. 회원 등급에 따른 할인 정책 적용

# 쇼핑몰에서 회원 등급에 따라 서로 다른 할인 정책을 적용하려고 합니다. 

def normal_discount(price):
	return price
		
def gold_discount(price):
		# 10% 할인
	return price * 0.9
 
		
def vip_discount(price):
		# 20% 할인
	return price * 0.8

def calculate_price(price, discount_func):
		# 전달 받은 함수 실행
	return float(discount_func(price))

print(calculate_price(100_000,normal_discount))
print(calculate_price(100_000,gold_discount))
print(calculate_price(100_000,vip_discount))