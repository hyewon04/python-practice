# 1. 학생 성적 분석 함수

# 학생의 점수 리스트를 전달 받아 합계, 평균, 최고 점수, 최저 점수를 반환하는 
# analyze_scores()

# 함수 정의:
def analyze_scores(scores):
    """
    학생의 점수를 분석합니다.

    Args:
        scores (list): 학생의 점수 리스트

    Returns:
        tuple: 합계, 평균, 최고 점수, 최저점수
    """
    total = sum(scores)
    average = total / len(scores)
    maximum = max(scores)
    minimum = min(scores)
    return total, average, maximum, minimum

scores = [80, 95, 70, 85, 90]
total, average, maximum, minimum = analyze_scores(scores)

print("합계:", total)
# 학생들의 평균을 계산한다.
print("평균:", average)
print("최고:", maximum)
print("최저:", minimum)

#help(analyze_scores)
print(analyze_scores.__doc__)