# score.py 

def total(*scores):
    """
    점수 합계 반환
    """
    return sum(scores)

def average(*scores):
    """
    점수 평균 반환
    """
    return sum(scores)/len(scores)

if __name__ == '__main__':
    print(total(80, 90, 100))
    print(average(80, 90, 100))