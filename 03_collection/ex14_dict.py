print("="*50)
print("4. 학생 별 평균과 합격 여부 구하기")
print("="*50)

students = {
    "Kim":[80,90,85],
    "Lee":[50,60,55],
    "park":[90,95,100]
}

for name, scores in students.items():
    average = sum(scores) / len(scores)
    if average >= 60:
        print(f'{name}: 평균 {average:.1f}점, 합격')
    else:
        print(f'{name}: 평균 {average:.1f}점, 불합격')

    # 대체 가능
    # result = " "
    # if average >= 60:
    #         result = "합격"
    #     else:
    #         result = "합격"
    # print(f'{name}: 평균 {average:.1f}점, {result}')