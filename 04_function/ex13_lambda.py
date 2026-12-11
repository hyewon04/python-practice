# 3. 학생 점수에 가산점 적용하기

# 학생들의 점수가 리스트에 저장되어 있습니다. 모든 학생의 점수에 5점을 추가하되, 
# 100점을 초과하지 않도록 처리하세요.

# 요구 사항:

# - map()과 lambda를 사용합니다.
# - 가산점은 5점입니다.
# - 최대 점수는 100점입니다.
# - 결과를 리스트로 변환합니다.

scores = [70, 85, 95, 100, 60]

# result = map(lambda score: score + 5 if score +5 <= 100 else score, scores)
result = map(lambda x : min(x+5,100),scores)  # noqa: C417

print(list(result))