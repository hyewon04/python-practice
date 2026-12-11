#  1. 학생 점수 처리 방법 선택하기

# 같은 학생 점수에 대해 어떤 함수를 전달하느냐에 따라 다른 결과를 만들 수 있습니다.

# def add_bonus() -> 점수 +=5
# get_grade()     -> 학점 

scores = [95, 80, 70, 60]

def add_bonus(score):
    return int(score + 5)

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
            return "C"
    elif score >= 60:
            return "D"
    else:
         return "F"
    

def process_scores(scores, func):
    result = []

    for score in scores:
        result.append(func(score))
    return result


print(process_scores(scores, add_bonus))
print(process_scores(scores, get_grade))