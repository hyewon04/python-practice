# 조건문 응용 문제
# 문제 1. 합격 여부 판정하기

written = None  # 필기 점수
practice = None # 실기 점수

written = int(input('필기 점수: '))
practice = int(input('실기 점수: '))

if written >= 60 and practice  >= 60:
    print('합격입니다.')
else:
    print('불합격입니다.')

