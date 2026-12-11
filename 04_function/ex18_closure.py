# 3. API 요청 횟수 제한하기

# 웹 서비스에서 API 요청 횟수를 제한하는 클로저를 작성하세요.

# 요구 사항

# - create_rate_limiter(limit) 함수를 작성합니다.
# - 내부 함수 request()를 정의 합니다.
# - 요청할 때마다 호출 횟수를 1증가 시킵니다.
# - 최대 요청 횟수를 초과하면 “요청 횟수 초과” 를 반환합니다.
# - nonlocal을 사용합니다.

def create_rate_limiter(limit):
    count = 0
    def request():
        nonlocal count
        if count >= limit:
            return '요청 횟수 초과'
        
        count  += 1
    
        return f'요청 성공 ({count}/{limit})'
    return request

api_request = create_rate_limiter(3)

print(api_request())
print(api_request())
print(api_request())
print(api_request())
print(api_request())